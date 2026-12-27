import uuid
import click
from db import get_conn

@click.group()
def cli():
    pass

def execute(sql, params):
    conn = get_conn()
    try:
        cur = conn.cursor()
        cur.execute(sql, params)
        conn.commit()
        return cur.rowcount
    finally:
        conn.close()

@cli.command()
@click.argument("titre")
@click.option("--code", default=None)
@click.option("--credits", default=3, type=int)
def add_course(titre, code, credits):
    code = code or "C" + uuid.uuid4().hex[:6].upper()
    execute("INSERT INTO cours (titre, code, credits) VALUES (%s, %s, %s)",
            (titre, code, credits))
    click.echo(f"Cours '{titre}' ajouté.")

@cli.command()
def list_courses():
    conn = get_conn()
    try:
        cur = conn.cursor()
        cur.execute("SELECT id, titre, code, credits FROM cours ORDER BY id")
        for id_, titre, code, credits in cur.fetchall():
            click.echo(f"{id_} | {titre} | {code} | {credits}")
    finally:
        conn.close()

@cli.command()
@click.argument("id_", type=int)
@click.argument("titre")
def update_course(id_, titre):
    n = execute("UPDATE cours SET titre=%s WHERE id=%s", (titre, id_))
    click.echo(f"{n} cours modifié.")

@cli.command()
@click.argument("id_", type=int)
def delete_course(id_):
    n = execute("DELETE FROM cours WHERE id=%s", (id_,))
    click.echo(f"{n} cours supprimé.")

if __name__ == "__main__":
    cli()