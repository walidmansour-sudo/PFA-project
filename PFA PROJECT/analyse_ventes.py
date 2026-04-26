"""
============================================================
  Analyse des Ventes - E-Commerce
============================================================
  Ce script :
    1. Génère un fichier ventes.csv
    2. Calcule le CA Brut, CA Net, TVA, CA Total
    3. Identifie le produit le plus rentable
    4. Exporte les résultats dans resultats_final.csv
    5. Affiche des graphiques Matplotlib dans tkinter
    6. Fenêtre CSV avec ajout / suppression de lignes
    7. (Nouveau) Graphique mis à jour en temps réel
       après chaque modification (ajout / suppression)
============================================================
"""

import csv
import os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.ticker as mticker
import pandas as pd
import tkinter as tk
from tkinter import ttk, messagebox
from PIL import Image, ImageTk

# ─────────────────────────────────────────────
# CHEMINS ABSOLUS
# ─────────────────────────────────────────────

BASE_DIR       = os.path.dirname(os.path.abspath(__file__))
VENTES_FILE    = os.path.join(BASE_DIR, "ventes.csv")
RESULTATS_FILE = os.path.join(BASE_DIR, "resultats_final.csv")
CHART_FILE     = os.path.join(BASE_DIR, "graphiques_ventes.png")
TVA_RATE       = 0.20

fieldnames = ["ID", "Prix", "Quantite", "Remise",
              "CA_Brut", "Remise_Valeur", "CA_Net", "TVA", "CA_Total"]

initial_data = [
    {"ID": 101, "Prix": 15.0,    "Quantite": 3,  "Remise": 10},
    {"ID": 102, "Prix": 25.0,    "Quantite": 2,  "Remise": 5},
    {"ID": 103, "Prix": 10.0,    "Quantite": 5,  "Remise": 0},
    {"ID": 104, "Prix": 50000.0, "Quantite": 1,  "Remise": 15},
    {"ID": 105, "Prix": 8.99,    "Quantite": 10, "Remise": 0},
]

if not os.path.exists(VENTES_FILE):
    with open(VENTES_FILE, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=["ID", "Prix", "Quantite", "Remise"])
        writer.writeheader()
        writer.writerows(initial_data)
    print(f"✔  Fichier '{VENTES_FILE}' créé avec {len(initial_data)} lignes (données initiales).\n")
else:
    print(f"✔  Fichier '{VENTES_FILE}' existant chargé — modifications précédentes conservées.\n")


# ─────────────────────────────────────────────
# 2. LECTURE & CALCULS INITIAUX
# ─────────────────────────────────────────────

def compute_results_from_ventes():
    """Lit ventes.csv et retourne la liste des résultats calculés."""
    results = []
    with open(VENTES_FILE, "r", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            pid        = int(float(row["ID"]))
            prix       = float(row["Prix"])
            quantite   = int(float(row["Quantite"]))
            remise_pct = float(row["Remise"])
            ca_brut       = prix * quantite
            remise_valeur = ca_brut * (remise_pct / 100)
            ca_net        = ca_brut - remise_valeur
            tva           = ca_net * TVA_RATE
            ca_total      = ca_net + tva
            results.append({
                "ID":            pid,
                "Prix":          prix,
                "Quantite":      quantite,
                "Remise":        remise_pct,
                "CA_Brut":       round(ca_brut,        2),
                "Remise_Valeur": round(remise_valeur,   2),
                "CA_Net":        round(ca_net,          2),
                "TVA":           round(tva,             2),
                "CA_Total":      round(ca_total,        2),
            })
    return results


results = compute_results_from_ventes()

ca_entreprise = sum(r["CA_Total"] for r in results)
print(f"{'─'*45}")
print(f"  CA Total de l'entreprise : {ca_entreprise:>12,.2f} €")
print(f"{'─'*45}\n")

best = max(results, key=lambda r: r["CA_Net"])
print(f"  Produit le plus rentable → ID {best['ID']}")
print(f"    Prix     : {best['Prix']:>10,.2f} €")
print(f"    Quantité : {best['Quantite']}")
print(f"    CA Net   : {best['CA_Net']:>10,.2f} €\n")

with open(RESULTATS_FILE, "w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=fieldnames)
    writer.writeheader()
    writer.writerows(results)

print(f"✔  Fichier '{RESULTATS_FILE}' recalculé depuis '{VENTES_FILE}' avec succès.\n")


# ─────────────────────────────────────────────
# GÉNÉRATION DU GRAPHIQUE (fonction réutilisable)
# ─────────────────────────────────────────────

def generate_chart(results_data):
    """
    Génère graphiques_ventes.png à partir de results_data.
    Appelée au démarrage ET après chaque ajout / suppression.
    """
    ids       = [str(r["ID"])   for r in results_data]
    ca_bruts  = [r["CA_Brut"]  for r in results_data]
    ca_nets   = [r["CA_Net"]   for r in results_data]
    ca_totaux = [r["CA_Total"] for r in results_data]

    fig, axes = plt.subplots(1, 3, figsize=(22, 7))
    fig.suptitle("Analyse des Ventes par Produit", fontsize=16, fontweight="bold")

    eur_fmt = mticker.FuncFormatter(lambda x, _: f"{x:,.0f} €".replace(",", " "))

    axes[0].bar(ids, ca_bruts, color="steelblue", edgecolor="white")
    axes[0].set_title("CA Brut par produit")
    axes[0].set_xlabel("ID Produit")
    axes[0].set_ylabel("Montant (€)")
    axes[0].yaxis.set_major_formatter(eur_fmt)

    axes[1].bar(ids, ca_nets, color="seagreen", edgecolor="white")
    axes[1].set_title("CA Net par produit")
    axes[1].set_xlabel("ID Produit")
    axes[1].yaxis.set_major_formatter(eur_fmt)

    if ca_totaux and any(v > 0 for v in ca_totaux):
        axes[2].pie(ca_totaux, labels=ids, autopct="%1.1f%%",
                    startangle=90, pctdistance=0.75)
    else:
        axes[2].text(0.5, 0.5, "Aucune donnée", ha="center", va="center",
                     transform=axes[2].transAxes, fontsize=12, color="gray")
    axes[2].set_title("Répartition du CA Total")

    plt.tight_layout()
    plt.savefig(CHART_FILE, dpi=200, bbox_inches="tight")
    plt.close(fig)
    print(f"✔  Graphiques mis à jour dans '{CHART_FILE}'.")


# Génération initiale
generate_chart(results)
print(f"✔  Graphiques sauvegardés dans '{CHART_FILE}'.\n")


# ─────────────────────────────────────────────
# FONCTIONS UTILITAIRES TKINTER
# ─────────────────────────────────────────────

def recalculate_row(prix, quantite, remise_pct):
    ca_brut       = prix * quantite
    remise_valeur = ca_brut * (remise_pct / 100)
    ca_net        = ca_brut - remise_valeur
    tva           = ca_net * TVA_RATE
    ca_total      = ca_net + tva
    return (
        round(ca_brut,        2),
        round(remise_valeur,  2),
        round(ca_net,         2),
        round(tva,            2),
        round(ca_total,       2),
    )


def save_ventes_csv(tree_ventes):
    rows = []
    for iid in tree_ventes.get_children():
        vals = tree_ventes.item(iid, "values")
        rows.append({"ID": vals[0], "Prix": vals[1],
                     "Quantite": vals[2], "Remise": vals[3]})
    with open(VENTES_FILE, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=["ID", "Prix", "Quantite", "Remise"])
        writer.writeheader()
        writer.writerows(rows)


def rebuild_results(tree_ventes, tree_results):
    """Recalcule les résultats, met à jour le Treeview et sauvegarde le CSV."""
    new_results = []
    for iid in tree_ventes.get_children():
        vals = tree_ventes.item(iid, "values")
        try:
            pid  = int(float(vals[0]))
            prix = float(vals[1])
            qty  = int(float(vals[2]))
            rem  = float(vals[3])
        except ValueError:
            continue
        ca_brut, rem_val, ca_net, tva, ca_total = recalculate_row(prix, qty, rem)
        new_results.append((pid, prix, qty, rem,
                            ca_brut, rem_val, ca_net, tva, ca_total))

    for iid in tree_results.get_children():
        tree_results.delete(iid)
    for row in new_results:
        tree_results.insert("", "end", values=row)

    with open(RESULTATS_FILE, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        for r in new_results:
            writer.writerow(dict(zip(fieldnames, r)))

    return new_results


def refresh_chart_window(new_results):
    """
    1. Régénère graphiques_ventes.png depuis new_results.
    2. Recharge l'image dans la fenêtre graphique instantanément.
    """
    # Convertir les tuples en dicts pour generate_chart
    dicts = [dict(zip(fieldnames, r)) for r in new_results]
    generate_chart(dicts)

    # Recharger depuis le fichier mis à jour
    try:
        new_img = Image.open(CHART_FILE)
        graph_state["original"] = new_img

        w = lbl_img.winfo_width()  - 8
        h = lbl_img.winfo_height() - 8
        if w < 50 or h < 50:
            w, h = 892, 312   # fallback si fenêtre pas encore rendue

        resized = new_img.resize((w, h), Image.LANCZOS)
        new_tk = ImageTk.PhotoImage(resized)
        lbl_img.config(image=new_tk)
        lbl_img.image = new_tk
        graph_state["current_tk"] = new_tk
    except Exception as e:
        print(f"  Impossible de recharger le graphique : {e}")


# ── Boîte de dialogue Ajouter un produit ──────────────────────────────────

class AddProductDialog(tk.Toplevel):
    def __init__(self, parent):
        super().__init__(parent)
        self.title("Ajouter un produit")
        self.resizable(False, False)
        self.grab_set()
        self.result = None

        pad = {"padx": 8, "pady": 4}
        fields = [("ID", ""), ("Prix (€)", ""), ("Quantité", ""), ("Remise (%)", "0")]

        self.entries = {}
        for i, (label, default) in enumerate(fields):
            tk.Label(self, text=label, anchor="w").grid(row=i, column=0, sticky="w", **pad)
            var = tk.StringVar(value=default)
            tk.Entry(self, textvariable=var, width=18).grid(row=i, column=1, **pad)
            self.entries[label] = var

        btn_frame = tk.Frame(self)
        btn_frame.grid(row=len(fields), column=0, columnspan=2, pady=8)
        tk.Button(btn_frame, text="✔ Ajouter",  width=10, command=self._confirm).pack(side="left", padx=4)
        tk.Button(btn_frame, text="✘ Annuler", width=10, command=self.destroy).pack(side="left",  padx=4)

    def _confirm(self):
        try:
            pid  = int(self.entries["ID"].get())
            prix = float(self.entries["Prix (€)"].get())
            qty  = int(self.entries["Quantité"].get())
            rem  = float(self.entries["Remise (%)"].get())
            if qty < 0 or not (0 <= rem <= 100):
                raise ValueError
        except ValueError:
            messagebox.showerror("Erreur de saisie",
                                 "Valeurs invalides :\n• ID : entier\n• Prix : décimal ≥ 0\n"
                                 "• Quantité : entier ≥ 0\n• Remise : 0–100", parent=self)
            return
        self.result = (pid, prix, qty, rem)
        self.destroy()


# ── Création d'un tableau Treeview ─────────────────────────────────────────

def create_table(frame, df):
    tree = ttk.Treeview(frame)
    tree["columns"] = list(df.columns)
    tree["show"]    = "headings"
    for col in df.columns:
        tree.heading(col, text=col)
        tree.column(col, width=120, anchor="center")
    for _, row in df.iterrows():
        tree.insert("", "end", values=list(row))
    sv = ttk.Scrollbar(frame, orient="vertical",   command=tree.yview)
    sh = ttk.Scrollbar(frame, orient="horizontal", command=tree.xview)
    tree.configure(yscrollcommand=sv.set, xscrollcommand=sh.set)
    tree.pack(side="left", fill="both", expand=True)
    sv.pack(side="right",  fill="y")
    sh.pack(side="bottom", fill="x")
    return tree


# ─────────────────────────────────────────────
# CONSTRUCTION DE L'INTERFACE
# ─────────────────────────────────────────────

root = tk.Tk()
root.withdraw()

# ── Fenêtre graphique (créée en premier pour que refresh_chart_window
#    puisse accéder à lbl_img dès le premier appel depuis on_add/on_remove) ──

win_graph = tk.Toplevel(root)
win_graph.title("Graphiques des ventes")
win_graph.resizable(True, True)

graph_state = {"original": None, "current_tk": None}

try:
    img_original = Image.open(CHART_FILE)
    graph_state["original"] = img_original

    root.update_idletasks()
    screen_w = root.winfo_screenwidth()
    screen_h = root.winfo_screenheight()
    WIN_W, WIN_H = 900, 320
    x = (screen_w - WIN_W) // 2
    y = (screen_h - WIN_H) // 2
    win_graph.geometry(f"{WIN_W}x{WIN_H}+{x}+{y}")

    img_resized = img_original.resize((WIN_W - 8, WIN_H - 8), Image.LANCZOS)
    img_tk = ImageTk.PhotoImage(img_resized)
    graph_state["current_tk"] = img_tk

    lbl_img = tk.Label(win_graph, image=img_tk, bg="white")
    lbl_img.image = img_tk
    lbl_img.pack(fill="both", expand=True, padx=4, pady=4)

    def on_resize(event):
        orig = graph_state["original"]
        if orig is None:
            return
        w, h = event.width - 8, event.height - 8
        if w < 50 or h < 50:
            return
        resized = orig.resize((w, h), Image.LANCZOS)
        new_tk = ImageTk.PhotoImage(resized)
        lbl_img.config(image=new_tk)
        lbl_img.image = new_tk
        graph_state["current_tk"] = new_tk

    lbl_img.bind("<Configure>", on_resize)

except Exception as e:
    win_graph.geometry("800x150")
    lbl_img = tk.Label(win_graph,
                       text=f"Impossible de charger le graphique :\n{CHART_FILE}\n\nErreur : {e}",
                       fg="red", justify="center")
    lbl_img.pack(pady=30)


# ── Fenêtre CSV Viewer ─────────────────────────────────────────────────────

win_csv = tk.Toplevel(root)
win_csv.title("Analyse des ventes — CSV Viewer")
win_csv.geometry("1050x480")

toolbar = tk.Frame(win_csv, bd=1, relief="raised", bg="#f0f0f0")
toolbar.pack(side="top", fill="x")

notebook = ttk.Notebook(win_csv)
notebook.pack(fill="both", expand=True, padx=8, pady=(4, 8))

tab1 = ttk.Frame(notebook);  notebook.add(tab1, text="Ventes CSV")
tab2 = ttk.Frame(notebook);  notebook.add(tab2, text="Résultats CSV")

tree_ventes  = create_table(tab1, pd.read_csv(VENTES_FILE))
tree_results = create_table(tab2, pd.read_csv(RESULTATS_FILE))


def on_add():
    dlg = AddProductDialog(win_csv)
    win_csv.wait_window(dlg)
    if dlg.result is None:
        return
    pid, prix, qty, rem = dlg.result
    tree_ventes.insert("", "end", values=(pid, prix, qty, rem))
    save_ventes_csv(tree_ventes)
    new_results = rebuild_results(tree_ventes, tree_results)
    refresh_chart_window(new_results)    # ← graphique mis à jour en temps réel
    messagebox.showinfo("Produit ajouté",
                        f"Produit ID {pid} ajouté.\nGraphique et fichiers mis à jour.",
                        parent=win_csv)


def on_remove():
    selected = tree_ventes.selection()
    if not selected:
        messagebox.showwarning("Aucune sélection",
                               "Sélectionnez au moins une ligne à supprimer.",
                               parent=win_csv)
        return
    ids_to_del = [tree_ventes.item(iid, "values")[0] for iid in selected]
    if not messagebox.askyesno("Confirmer la suppression",
                               f"Supprimer {len(selected)} produit(s) : "
                               f"ID {', '.join(ids_to_del)} ?",
                               parent=win_csv):
        return
    for iid in selected:
        tree_ventes.delete(iid)
    save_ventes_csv(tree_ventes)
    new_results = rebuild_results(tree_ventes, tree_results)
    refresh_chart_window(new_results)    # ← graphique mis à jour en temps réel
    messagebox.showinfo("Suppression effectuée",
                        f"{len(selected)} produit(s) supprimé(s).\nGraphique et fichiers mis à jour.",
                        parent=win_csv)


def on_tab_changed(event):
    if notebook.index("current") == 0:
        toolbar.pack(side="top", fill="x", before=notebook)
    else:
        toolbar.pack_forget()


notebook.bind("<<NotebookTabChanged>>", on_tab_changed)

tk.Button(toolbar, text="➕  Ajouter un produit",
          bg="#4caf50", fg="white", relief="flat",
          padx=10, pady=4, cursor="hand2",
          command=on_add).pack(side="left", padx=6, pady=4)

tk.Button(toolbar, text="🗑  Supprimer la sélection",
          bg="#f44336", fg="white", relief="flat",
          padx=10, pady=4, cursor="hand2",
          command=on_remove).pack(side="left", padx=2, pady=4)

tk.Label(toolbar,
         text="(Sélectionnez une ou plusieurs lignes pour supprimer)",
         bg="#f0f0f0", fg="#666", font=("TkDefaultFont", 9, "italic")
         ).pack(side="left", padx=12)


# ── Fermeture indépendante ─────────────────────────────────────────────────
open_windows = {"csv": True, "graph": True}

def on_close_csv():
    open_windows["csv"] = False
    win_csv.destroy()
    if not any(open_windows.values()):
        root.quit()

def on_close_graph():
    open_windows["graph"] = False
    win_graph.destroy()
    if not any(open_windows.values()):
        root.quit()

win_csv.protocol("WM_DELETE_WINDOW",   on_close_csv)
win_graph.protocol("WM_DELETE_WINDOW", on_close_graph)

root.mainloop()