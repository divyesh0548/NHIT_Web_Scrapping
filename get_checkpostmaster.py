"""Export the complete checkpostmaster table to a CSV file."""

from __future__ import annotations

import argparse
from pathlib import Path

import psycopg2

from config import DB_HOST, DB_NAME, DB_PASSWORD, DB_PORT, DB_USER


def export_checkpostmaster(output_path: str | Path = "checkpostmaster.csv") -> Path:
    """Write a consistent snapshot of public.checkpostmaster to CSV."""
    output = Path(output_path).expanduser().resolve()
    output.parent.mkdir(parents=True, exist_ok=True)

    copy_query = (
        'COPY (SELECT * FROM public."checkpostmaster") '
        "TO STDOUT WITH (FORMAT CSV, HEADER TRUE)"
    )

    with psycopg2.connect(
        host=DB_HOST,
        port=DB_PORT,
        dbname=DB_NAME,
        user=DB_USER,
        password=DB_PASSWORD,
    ) as connection:
        with connection.cursor() as cursor:
            with output.open("w", encoding="utf-8", newline="") as csv_file:
                cursor.copy_expert(copy_query, csv_file)

    print(f"Exported checkpostmaster to {output}")
    return output


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Export the complete checkpostmaster table to CSV."
    )
    parser.add_argument(
        "output",
        nargs="?",
        default="checkpostmaster.csv",
        help="Output CSV path (default: checkpostmaster.csv)",
    )
    args = parser.parse_args()
    export_checkpostmaster(args.output)


if __name__ == "__main__":
    main()
