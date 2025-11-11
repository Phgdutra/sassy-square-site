"""Data storage utilities for the client management application."""
from __future__ import annotations

import json
from dataclasses import dataclass, field, asdict
from pathlib import Path
from typing import Dict, List, Optional
from uuid import uuid4


@dataclass
class ServiceRecord:
    """Represents a service and its pricing details."""

    id: str
    name: str
    hours: float
    hourly_rate: float
    equipment_cost: float
    other_cost: float
    markup_percent: float
    notes: str = ""

    @property
    def base_cost(self) -> float:
        return (self.hours * self.hourly_rate) + self.equipment_cost + self.other_cost

    @property
    def recommended_price(self) -> float:
        return self.base_cost * (1 + (self.markup_percent / 100))


@dataclass
class ClientRecord:
    """Represents a client with associated services."""

    id: str
    name: str
    contact: str
    notes: str = ""
    services: List[ServiceRecord] = field(default_factory=list)


class DataStore:
    """JSON-backed persistence layer for clients and services."""

    def __init__(self, data_file: Path) -> None:
        self.data_file = Path(data_file)
        self.data_file.parent.mkdir(parents=True, exist_ok=True)
        if not self.data_file.exists():
            self._write({"clients": []})

    def _read(self) -> Dict[str, List[Dict]]:
        with self.data_file.open("r", encoding="utf-8") as handle:
            return json.load(handle)

    def _write(self, payload: Dict[str, List[Dict]]) -> None:
        with self.data_file.open("w", encoding="utf-8") as handle:
            json.dump(payload, handle, indent=2, ensure_ascii=False)

    def load_clients(self) -> List[ClientRecord]:
        data = self._read()
        clients: List[ClientRecord] = []
        for raw_client in data.get("clients", []):
            services = [ServiceRecord(**service) for service in raw_client.get("services", [])]
            clients.append(
                ClientRecord(
                    id=raw_client["id"],
                    name=raw_client.get("name", ""),
                    contact=raw_client.get("contact", ""),
                    notes=raw_client.get("notes", ""),
                    services=services,
                )
            )
        return clients

    def save_clients(self, clients: List[ClientRecord]) -> None:
        payload = {
            "clients": [
                {
                    **asdict(client),
                    "services": [asdict(service) for service in client.services],
                }
                for client in clients
            ]
        }
        self._write(payload)

    def create_client(self, name: str, contact: str, notes: str = "") -> ClientRecord:
        new_client = ClientRecord(id=str(uuid4()), name=name, contact=contact, notes=notes)
        clients = self.load_clients()
        clients.append(new_client)
        self.save_clients(clients)
        return new_client

    def update_client(self, updated_client: ClientRecord) -> None:
        clients = self.load_clients()
        for index, client in enumerate(clients):
            if client.id == updated_client.id:
                clients[index] = updated_client
                self.save_clients(clients)
                return
        raise ValueError(f"Cliente com id {updated_client.id} não encontrado.")

    def delete_client(self, client_id: str) -> None:
        clients = [client for client in self.load_clients() if client.id != client_id]
        self.save_clients(clients)

    def create_service(
        self,
        client_id: str,
        name: str,
        hours: float,
        hourly_rate: float,
        equipment_cost: float,
        other_cost: float,
        markup_percent: float,
        notes: str = "",
    ) -> ServiceRecord:
        clients = self.load_clients()
        for client in clients:
            if client.id == client_id:
                service = ServiceRecord(
                    id=str(uuid4()),
                    name=name,
                    hours=hours,
                    hourly_rate=hourly_rate,
                    equipment_cost=equipment_cost,
                    other_cost=other_cost,
                    markup_percent=markup_percent,
                    notes=notes,
                )
                client.services.append(service)
                self.save_clients(clients)
                return service
        raise ValueError(f"Cliente com id {client_id} não encontrado.")

    def update_service(self, client_id: str, updated_service: ServiceRecord) -> None:
        clients = self.load_clients()
        for client in clients:
            if client.id == client_id:
                for index, service in enumerate(client.services):
                    if service.id == updated_service.id:
                        client.services[index] = updated_service
                        self.save_clients(clients)
                        return
        raise ValueError(f"Serviço com id {updated_service.id} não encontrado para o cliente {client_id}.")

    def delete_service(self, client_id: str, service_id: str) -> None:
        clients = self.load_clients()
        for client in clients:
            if client.id == client_id:
                client.services = [service for service in client.services if service.id != service_id]
                self.save_clients(clients)
                return
        raise ValueError(f"Serviço com id {service_id} não encontrado para o cliente {client_id}.")


DEFAULT_DATA_PATH = Path.home() / ".sassy_square" / "clients.json"


def get_store(path: Optional[Path] = None) -> DataStore:
    """Factory that returns a datastore bound to the provided path."""

    return DataStore(path or DEFAULT_DATA_PATH)
