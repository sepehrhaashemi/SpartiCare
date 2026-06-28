from datetime import datetime

from app.database.database import get_connection


def save_report(
    user_id,
    weight,
    dose,
    side_effects,
    exercise,
    notes,
):
    conn = get_connection()

    cursor = conn.cursor()

    cursor.execute(
        """
        INSERT INTO reports
        (
            user_id,
            report_date,
            weight,
            dose,
            side_effects,
            exercise,
            notes
        )
        VALUES
        (?, ?, ?, ?, ?, ?, ?)
        """,
        (
            user_id,
            datetime.now().strftime("%Y-%m-%d %H:%M"),
            weight,
            dose,
            side_effects,
            exercise,
            notes,
        ),
    )

    conn.commit()
    conn.close()