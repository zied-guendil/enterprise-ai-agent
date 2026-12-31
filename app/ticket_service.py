import sqlite3

from pathlib import Path
from datetime import datetime, timezone
from contextlib import closing


DB_PATH = (
    Path(__file__).resolve().parent.parent
    / "data"
    / "tickets.db"
)


# Initialiser la base de tickets
def initialize_database():

    DB_PATH.parent.mkdir(parents=True, exist_ok=True)

    with closing(sqlite3.connect(DB_PATH)) as connection:

        with connection:

            connection.execute("""
                CREATE TABLE IF NOT EXISTS tickets (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    description TEXT NOT NULL,
                    status TEXT NOT NULL,
                    created_at TEXT NOT NULL
                )
            """)


# Créer un ticket d'intervention
def create_ticket(description):

    description = description.strip()

    if not description:
        raise ValueError("La description est obligatoire.")

    initialize_database()

    created_at = datetime.now(timezone.utc).isoformat()

    with closing(sqlite3.connect(DB_PATH)) as connection:

        with connection:

            cursor = connection.execute("""
                INSERT INTO tickets
                    (description, status, created_at)
                VALUES (?, ?, ?)
            """, (description, "OPEN", created_at))

            ticket_id = cursor.lastrowid

    return {
        "id": f"TCK-{ticket_id:06d}",
        "description": description,
        "status": "OPEN",
        "created_at": created_at
    }


# Consulter les tickets enregistrés
def list_tickets():

    initialize_database()

    with closing(sqlite3.connect(DB_PATH)) as connection:

        rows = connection.execute("""
            SELECT id, description, status, created_at
            FROM tickets
            ORDER BY id DESC
        """).fetchall()

    return [
        {
            "id": f"TCK-{row[0]:06d}",
            "description": row[1],
            "status": row[2],
            "created_at": row[3]
        }
        for row in rows
    ]


# Test du service
if __name__ == "__main__":

    ticket = create_ticket(
        "Panne électrique sur un équipement industriel."
    )

    print("Ticket créé avec succès.")

    for key, value in ticket.items():
        print(f"{key} : {value}")