"""Aplicativo desktop para gerenciar clientes e serviços da Sassy Square."""
from __future__ import annotations

import tkinter as tk
from tkinter import messagebox, ttk
from typing import Dict, List, Optional

from .data_store import ClientRecord, DataStore, ServiceRecord, get_store


class ClientManagerApp:
    """Interface gráfica para gerenciar clientes e calcular serviços."""

    def __init__(self, root: tk.Tk, store: Optional[DataStore] = None) -> None:
        self.root = root
        self.root.title("Gerenciador de Clientes - Sassy Square")
        self.store = store or get_store()
        self.clients: List[ClientRecord] = self.store.load_clients()
        self.selected_client: Optional[ClientRecord] = None
        self.selected_service: Optional[ServiceRecord] = None

        self.colors = self._configure_theme()
        self._build_ui()
        self._refresh_client_list()

    # ------------------------------------------------------------------
    # UI construction
    # ------------------------------------------------------------------
    def _configure_theme(self) -> Dict[str, str]:
        colors: Dict[str, str] = {
            "bg": "#f4efed",
            "card": "#ffffff",
            "header": "#200735",
            "on_header": "#ffffff",
            "accent": "#ff5a7a",
            "accent_active": "#ff3c61",
            "on_accent": "#ffffff",
            "text": "#2d203b",
            "muted": "#7b6d89",
            "highlight": "#ffd965",
            "highlight_text": "#200735",
            "input": "#f9f2ef",
            "tagline": "#f0e8ff",
        }

        self.root.configure(bg=colors["bg"])
        self.root.option_add("*Font", "Segoe UI 10")

        style = ttk.Style(self.root)
        if "vista" in style.theme_names():
            style.theme_use("vista")
        elif "clam" in style.theme_names():
            style.theme_use("clam")
        else:
            style.theme_use(style.theme_names()[0])

        style.configure("Main.TFrame", background=colors["bg"])
        style.configure("Card.TFrame", background=colors["card"], borderwidth=0, relief=tk.FLAT)
        style.configure("TLabel", background=colors["card"], foreground=colors["text"], font=("Segoe UI", 10))
        style.configure("CardHeading.TLabel", background=colors["card"], foreground=colors["header"], font=("Segoe UI", 12, "bold"))
        style.configure("Muted.TLabel", background=colors["card"], foreground=colors["muted"], font=("Segoe UI", 10))
        style.configure("Body.TLabel", background=colors["card"], foreground=colors["text"], font=("Segoe UI", 10))
        style.configure("Price.TLabel", background=colors["card"], foreground=colors["accent"], font=("Segoe UI", 16, "bold"))

        style.configure(
            "Accent.TButton",
            background=colors["accent"],
            foreground=colors["on_accent"],
            padding=(12, 8),
            borderwidth=0,
            focusthickness=3,
            focuscolor=colors["accent"],
            font=("Segoe UI", 10, "bold"),
        )
        style.map(
            "Accent.TButton",
            background=[("pressed", colors["header"]), ("active", colors["accent_active"]), ("!disabled", colors["accent"])],
            foreground=[("disabled", colors["muted"])],
        )

        style.configure(
            "Secondary.TButton",
            background=colors["header"],
            foreground=colors["on_header"],
            padding=(12, 8),
            borderwidth=0,
            focusthickness=3,
            focuscolor=colors["header"],
            font=("Segoe UI", 10, "bold"),
        )
        style.map(
            "Secondary.TButton",
            background=[("pressed", colors["accent_active"]), ("active", colors["accent"])],
            foreground=[("disabled", colors["muted"])],
        )

        style.configure(
            "TEntry",
            fieldbackground=colors["input"],
            insertcolor=colors["accent"],
            foreground=colors["text"],
            padding=6,
        )
        style.map(
            "TEntry",
            fieldbackground=[("disabled", colors["bg"])],
        )

        return colors

    def _build_ui(self) -> None:
        self.root.geometry("1000x640")
        self.root.minsize(960, 600)

        main_frame = ttk.Frame(self.root, padding=(24, 18, 24, 24), style="Main.TFrame")
        main_frame.pack(fill=tk.BOTH, expand=True)

        header = tk.Frame(main_frame, bg=self.colors["header"], height=80, bd=0, highlightthickness=0)
        header.pack(fill=tk.X, side=tk.TOP, pady=(0, 24))
        header.pack_propagate(False)

        tk.Label(
            header,
            text="Sassy Square Studio",
            font=("Segoe UI", 20, "bold"),
            fg=self.colors["on_header"],
            bg=self.colors["header"],
        ).pack(side=tk.LEFT, padx=(24, 12), pady=18)

        highlight = tk.Label(
            header,
            text="marketing com atitude",
            font=("Segoe UI", 11, "bold"),
            fg=self.colors["highlight_text"],
            bg=self.colors["highlight"],
            padx=16,
            pady=8,
        )
        highlight.pack(side=tk.LEFT, pady=18)

        tk.Label(
            header,
            text="Gerencie clientes, custos e propostas em um só lugar.",
            font=("Segoe UI", 11),
            fg=self.colors["tagline"],
            bg=self.colors["header"],
        ).pack(side=tk.RIGHT, padx=(12, 24))

        content = ttk.Frame(main_frame, style="Main.TFrame")
        content.pack(fill=tk.BOTH, expand=True)

        # Clients list panel -------------------------------------------------
        client_panel = ttk.Frame(content, style="Card.TFrame", padding=18)
        client_panel.pack(side=tk.LEFT, fill=tk.Y, padx=(0, 20))

        ttk.Label(client_panel, text="Clientes", style="CardHeading.TLabel").pack(anchor=tk.W)
        self.client_list = tk.Listbox(
            client_panel,
            height=20,
            width=30,
            bg=self.colors["input"],
            fg=self.colors["text"],
            selectbackground=self.colors["accent"],
            selectforeground=self.colors["on_accent"],
            highlightthickness=0,
            bd=0,
            activestyle="none",
        )
        self.client_list.pack(fill=tk.Y, expand=True, pady=(12, 12))
        self.client_list.configure(font=("Segoe UI", 10))
        self.client_list.bind("<<ListboxSelect>>", self._on_client_select)

        client_btn_frame = ttk.Frame(client_panel, style="Card.TFrame")
        client_btn_frame.pack(fill=tk.X, pady=(0, 8))
        ttk.Button(client_btn_frame, text="Novo", style="Secondary.TButton", command=self._new_client).pack(
            fill=tk.X, pady=4
        )
        ttk.Button(client_btn_frame, text="Salvar", style="Accent.TButton", command=self._save_client).pack(
            fill=tk.X, pady=4
        )
        ttk.Button(client_btn_frame, text="Remover", style="Accent.TButton", command=self._delete_client).pack(
            fill=tk.X, pady=4
        )

        # Client details -----------------------------------------------------
        detail_panel = ttk.Frame(content, style="Main.TFrame", padding=(24, 0, 0, 0))
        detail_panel.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)

        client_group = ttk.Frame(detail_panel, style="Card.TFrame", padding=18)
        client_group.pack(fill=tk.X)

        ttk.Label(client_group, text="Dados do Cliente", style="CardHeading.TLabel").grid(
            row=0, column=0, columnspan=2, sticky=tk.W, pady=(0, 8)
        )

        self.client_name_var = tk.StringVar()
        self.client_contact_var = tk.StringVar()
        self.client_notes = tk.Text(client_group, height=3, width=40)

        ttk.Label(client_group, text="Nome").grid(row=1, column=0, sticky=tk.W, pady=4)
        ttk.Entry(client_group, textvariable=self.client_name_var).grid(row=1, column=1, sticky=tk.EW, pady=4)

        ttk.Label(client_group, text="Contato").grid(row=2, column=0, sticky=tk.W, pady=4)
        ttk.Entry(client_group, textvariable=self.client_contact_var).grid(row=2, column=1, sticky=tk.EW, pady=4)

        ttk.Label(client_group, text="Notas").grid(row=3, column=0, sticky=tk.NW, pady=4)
        self.client_notes.grid(row=3, column=1, sticky=tk.EW, pady=4)

        client_group.columnconfigure(1, weight=1)

        # Services -----------------------------------------------------------
        service_group = ttk.Frame(detail_panel, style="Card.TFrame", padding=18)
        service_group.pack(fill=tk.BOTH, expand=True, pady=(24, 0))
        service_group.columnconfigure(1, weight=1)
        service_group.rowconfigure(0, weight=1)

        service_list_panel = ttk.Frame(service_group, style="Card.TFrame")
        service_list_panel.grid(row=0, column=0, sticky=tk.NS, padx=(0, 16))

        ttk.Label(service_list_panel, text="Serviços do cliente").pack(anchor=tk.W)
        self.service_list = tk.Listbox(
            service_list_panel,
            height=12,
            bg=self.colors["input"],
            fg=self.colors["text"],
            selectbackground=self.colors["accent"],
            selectforeground=self.colors["on_accent"],
            highlightthickness=0,
            bd=0,
            activestyle="none",
        )
        self.service_list.pack(fill=tk.BOTH, expand=True, pady=(12, 12))
        self.service_list.configure(font=("Segoe UI", 10))
        self.service_list.bind("<<ListboxSelect>>", self._on_service_select)

        service_btn_frame = ttk.Frame(service_list_panel, style="Card.TFrame")
        service_btn_frame.pack(fill=tk.X)
        ttk.Button(service_btn_frame, text="Novo", style="Secondary.TButton", command=self._new_service).pack(
            fill=tk.X, pady=4
        )
        ttk.Button(service_btn_frame, text="Salvar", style="Accent.TButton", command=self._save_service).pack(
            fill=tk.X, pady=4
        )
        ttk.Button(service_btn_frame, text="Remover", style="Accent.TButton", command=self._delete_service).pack(
            fill=tk.X, pady=4
        )

        service_form = ttk.Frame(service_group, padding=(8, 0), style="Card.TFrame")
        service_form.grid(row=0, column=1, sticky=tk.NSEW)

        self.service_name_var = tk.StringVar()
        self.service_hours_var = tk.StringVar()
        self.service_rate_var = tk.StringVar()
        self.service_equipment_var = tk.StringVar()
        self.service_other_var = tk.StringVar()
        self.service_markup_var = tk.StringVar(value="20")
        self.service_notes = tk.Text(service_form, height=4)

        self.price_var = tk.StringVar(value="R$ 0,00")
        self.cost_breakdown_var = tk.StringVar(value="Custos detalhados aparecerão aqui.")

        row = 0
        ttk.Label(service_form, text="Nome do serviço").grid(row=row, column=0, sticky=tk.W, pady=4)
        ttk.Entry(service_form, textvariable=self.service_name_var).grid(row=row, column=1, sticky=tk.EW, pady=4)

        row += 1
        ttk.Label(service_form, text="Horas trabalhadas").grid(row=row, column=0, sticky=tk.W, pady=4)
        ttk.Entry(service_form, textvariable=self.service_hours_var).grid(row=row, column=1, sticky=tk.EW, pady=4)

        row += 1
        ttk.Label(service_form, text="Valor por hora (R$)").grid(row=row, column=0, sticky=tk.W, pady=4)
        ttk.Entry(service_form, textvariable=self.service_rate_var).grid(row=row, column=1, sticky=tk.EW, pady=4)

        row += 1
        ttk.Label(service_form, text="Custo de equipamentos (R$)").grid(row=row, column=0, sticky=tk.W, pady=4)
        ttk.Entry(service_form, textvariable=self.service_equipment_var).grid(row=row, column=1, sticky=tk.EW, pady=4)

        row += 1
        ttk.Label(service_form, text="Outros custos (R$)").grid(row=row, column=0, sticky=tk.W, pady=4)
        ttk.Entry(service_form, textvariable=self.service_other_var).grid(row=row, column=1, sticky=tk.EW, pady=4)

        row += 1
        ttk.Label(service_form, text="Markup (%)").grid(row=row, column=0, sticky=tk.W, pady=4)
        ttk.Entry(service_form, textvariable=self.service_markup_var).grid(row=row, column=1, sticky=tk.EW, pady=4)

        row += 1
        ttk.Label(service_form, text="Notas do serviço").grid(row=row, column=0, sticky=tk.W, pady=4)
        self.service_notes.grid(row=row, column=1, sticky=tk.EW, pady=4)

        row += 1
        ttk.Label(service_form, text="Preço sugerido", style="Muted.TLabel").grid(
            row=row, column=0, sticky=tk.W, pady=(12, 4)
        )
        ttk.Label(service_form, textvariable=self.price_var, style="Price.TLabel").grid(
            row=row, column=1, sticky=tk.W
        )

        row += 1
        ttk.Label(service_form, text="Resumo de custos", style="Muted.TLabel").grid(
            row=row, column=0, sticky=tk.W, pady=4
        )
        ttk.Label(
            service_form,
            textvariable=self.cost_breakdown_var,
            wraplength=420,
            justify=tk.LEFT,
            style="Body.TLabel",
        ).grid(row=row, column=1, sticky=tk.W)

        service_form.columnconfigure(1, weight=1)

        self.client_notes.configure(
            bg=self.colors["input"],
            fg=self.colors["text"],
            insertbackground=self.colors["accent"],
            highlightthickness=0,
            bd=0,
            wrap=tk.WORD,
        )
        self.service_notes.configure(
            bg=self.colors["input"],
            fg=self.colors["text"],
            insertbackground=self.colors["accent"],
            highlightthickness=0,
            bd=0,
            wrap=tk.WORD,
        )

    # ------------------------------------------------------------------
    # Client handling
    # ------------------------------------------------------------------
    def _refresh_client_list(self) -> None:
        self.client_list.delete(0, tk.END)
        for client in self.clients:
            self.client_list.insert(tk.END, client.name)
        if self.clients:
            self.client_list.selection_set(0)
            self._on_client_select()
        else:
            self._new_client(clear_list_selection=True)

    def _new_client(self, clear_list_selection: bool = False) -> None:
        if clear_list_selection:
            self.client_list.selection_clear(0, tk.END)
        self.selected_client = None
        self.client_name_var.set("")
        self.client_contact_var.set("")
        self.client_notes.delete("1.0", tk.END)
        self.service_list.delete(0, tk.END)
        self._clear_service_form()

    def _save_client(self) -> None:
        name = self.client_name_var.get().strip()
        contact = self.client_contact_var.get().strip()
        notes = self.client_notes.get("1.0", tk.END).strip()

        if not name:
            messagebox.showwarning("Dados incompletos", "Informe o nome do cliente.")
            return

        if self.selected_client is None:
            new_client = ClientRecord(id="temp", name=name, contact=contact, notes=notes, services=[])
            created = self.store.create_client(name, contact, notes)
            self.clients.append(created)
            self.selected_client = created
            self._refresh_client_list()
            self._select_client_by_id(created.id)
        else:
            self.selected_client.name = name
            self.selected_client.contact = contact
            self.selected_client.notes = notes
            self.store.update_client(self.selected_client)
            self._refresh_client_list()
            self._select_client_by_id(self.selected_client.id)

    def _delete_client(self) -> None:
        if not self.selected_client:
            messagebox.showinfo("Selecione um cliente", "Escolha um cliente para remover.")
            return

        if messagebox.askyesno("Remover cliente", f"Deseja remover {self.selected_client.name}?"):
            self.store.delete_client(self.selected_client.id)
            self.clients = [c for c in self.clients if c.id != self.selected_client.id]
            self.selected_client = None
            self._refresh_client_list()

    def _select_client_by_id(self, client_id: str) -> None:
        for index, client in enumerate(self.clients):
            if client.id == client_id:
                self.client_list.selection_clear(0, tk.END)
                self.client_list.selection_set(index)
                self.client_list.see(index)
                self._on_client_select()
                break

    def _on_client_select(self, event: Optional[tk.Event] = None) -> None:
        if not self.client_list.curselection():
            return
        index = self.client_list.curselection()[0]
        self.selected_client = self.clients[index]

        self.client_name_var.set(self.selected_client.name)
        self.client_contact_var.set(self.selected_client.contact)
        self.client_notes.delete("1.0", tk.END)
        self.client_notes.insert(tk.END, self.selected_client.notes)

        self._refresh_service_list()
        self._clear_service_form()

    # ------------------------------------------------------------------
    # Service handling
    # ------------------------------------------------------------------
    def _refresh_service_list(self) -> None:
        self.service_list.delete(0, tk.END)
        if not self.selected_client:
            return
        for service in self.selected_client.services:
            label = f"{service.name} - R$ {service.recommended_price:,.2f}"
            self.service_list.insert(tk.END, label)

    def _clear_service_form(self) -> None:
        self.selected_service = None
        self.service_name_var.set("")
        self.service_hours_var.set("")
        self.service_rate_var.set("")
        self.service_equipment_var.set("")
        self.service_other_var.set("")
        self.service_markup_var.set("20")
        self.service_notes.delete("1.0", tk.END)
        self.price_var.set("R$ 0,00")
        self.cost_breakdown_var.set("Custos detalhados aparecerão aqui.")

    def _new_service(self) -> None:
        if not self.selected_client:
            messagebox.showinfo("Selecione um cliente", "Escolha um cliente antes de criar um serviço.")
            return
        self._clear_service_form()

    def _save_service(self) -> None:
        if not self.selected_client:
            messagebox.showinfo("Selecione um cliente", "Escolha um cliente antes de salvar um serviço.")
            return

        try:
            service = self._build_service_from_form()
        except ValueError as error:
            messagebox.showwarning("Dados inválidos", str(error))
            return

        if self.selected_service is None:
            created = self.store.create_service(
                self.selected_client.id,
                name=service.name,
                hours=service.hours,
                hourly_rate=service.hourly_rate,
                equipment_cost=service.equipment_cost,
                other_cost=service.other_cost,
                markup_percent=service.markup_percent,
                notes=service.notes,
            )
            self.selected_client.services.append(created)
            self.selected_service = created
        else:
            service.id = self.selected_service.id
            for index, existing in enumerate(self.selected_client.services):
                if existing.id == self.selected_service.id:
                    self.selected_client.services[index] = service
                    break
            self.store.update_service(self.selected_client.id, service)
            self.selected_service = service

        self._refresh_service_list()
        self._display_service_summary(self.selected_service or service)

    def _delete_service(self) -> None:
        if not self.selected_client or not self.selected_service:
            messagebox.showinfo("Selecione um serviço", "Escolha um serviço para remover.")
            return

        if messagebox.askyesno("Remover serviço", f"Deseja remover {self.selected_service.name}?"):
            self.store.delete_service(self.selected_client.id, self.selected_service.id)
            self.selected_client.services = [
                service for service in self.selected_client.services if service.id != self.selected_service.id
            ]
            self._refresh_service_list()
            self._clear_service_form()

    def _on_service_select(self, event: Optional[tk.Event] = None) -> None:
        if not self.selected_client or not self.service_list.curselection():
            return
        index = self.service_list.curselection()[0]
        self.selected_service = self.selected_client.services[index]

        service = self.selected_service
        self.service_name_var.set(service.name)
        self.service_hours_var.set(f"{service.hours}")
        self.service_rate_var.set(f"{service.hourly_rate}")
        self.service_equipment_var.set(f"{service.equipment_cost}")
        self.service_other_var.set(f"{service.other_cost}")
        self.service_markup_var.set(f"{service.markup_percent}")
        self.service_notes.delete("1.0", tk.END)
        self.service_notes.insert(tk.END, service.notes)

        self._display_service_summary(service)

    def _build_service_from_form(self) -> ServiceRecord:
        name = self.service_name_var.get().strip()
        if not name:
            raise ValueError("Informe o nome do serviço.")

        try:
            hours = float(self.service_hours_var.get())
            hourly_rate = float(self.service_rate_var.get())
            equipment_cost = float(self.service_equipment_var.get() or 0)
            other_cost = float(self.service_other_var.get() or 0)
            markup = float(self.service_markup_var.get() or 0)
        except ValueError as error:
            raise ValueError("Verifique se os campos numéricos possuem valores válidos.") from error

        notes = self.service_notes.get("1.0", tk.END).strip()

        return ServiceRecord(
            id="temp",
            name=name,
            hours=max(hours, 0.0),
            hourly_rate=max(hourly_rate, 0.0),
            equipment_cost=max(equipment_cost, 0.0),
            other_cost=max(other_cost, 0.0),
            markup_percent=max(markup, 0.0),
            notes=notes,
        )

    def _display_service_summary(self, service: ServiceRecord) -> None:
        self.price_var.set(f"R$ {service.recommended_price:,.2f}")
        breakdown = (
            f"Horas ({service.hours}h x R$ {service.hourly_rate:,.2f}) = R$ {service.hours * service.hourly_rate:,.2f}\n"
            f"Equipamentos = R$ {service.equipment_cost:,.2f}\n"
            f"Outros custos = R$ {service.other_cost:,.2f}\n"
            f"Custo base = R$ {service.base_cost:,.2f}\n"
            f"Markup {service.markup_percent:.0f}% = R$ {(service.recommended_price - service.base_cost):,.2f}"
        )
        self.cost_breakdown_var.set(breakdown)


def run_app() -> None:
    root = tk.Tk()
    ClientManagerApp(root)
    root.mainloop()


if __name__ == "__main__":
    run_app()
