import os
import json
import pg8000.dbapi


def get_connection():

    password = os.getenv("MONITOR_DB_PASSWORD")

    if not password:
        raise RuntimeError("Database password is missing")

    return pg8000.dbapi.connect(
        host="127.0.0.1",
        port=5434,
        database="cloud_monitor",
        user="monitoruser",
        password=password,
        timeout=5
    )
    
def save_incident(data, analysis):

    conn = get_connection()

    try:
        cursor = conn.cursor()

        cursor.execute("""
            INSERT INTO incidents (
                severity,
                anomalies,
                analysis
            )
            VALUES (%s, %s::jsonb, %s)
            RETURNING id
        """, (
            data["status"],
            json.dumps(data["anomalies"]),
            analysis
        ))

        incident_id = cursor.fetchone()[0]

        conn.commit()

        return incident_id

    except Exception:
        conn.rollback()
        raise

    finally:
        conn.close()
        
def get_incidents():

    conn = get_connection()

    try:
        cursor = conn.cursor()

        cursor.execute("""
            SELECT
                id,
                severity,
                anomalies::text,
                analysis,
                created_at
            FROM incidents
            ORDER BY created_at DESC, id DESC
            LIMIT 50
        """)

        rows = cursor.fetchall()

        return [
            {
                "id": row[0],
                "severity": row[1],
                "anomalies": json.loads(row[2]),
                "analysis": row[3],
                "created_at": row[4].isoformat()
            }
            for row in rows
        ]

    finally:
        conn.close()
        
def save_alert_incident(alert_key, severity, anomaly):
    conn = get_connection()

    try:
        cursor = conn.cursor()

        cursor.execute(
            """
            INSERT INTO incidents (
                alert_key,
                severity,
                anomalies
            )
            VALUES (%s, %s, %s::jsonb)
            ON CONFLICT (alert_key) DO NOTHING
            RETURNING id
            """,
            (
                alert_key,
                severity,
                json.dumps([anomaly])
            )
        )

        row = cursor.fetchone()
        conn.commit()

        return row[0] if row else None

    except Exception:
        conn.rollback()
        raise

    finally:
        conn.close()
        
def get_incident(incident_id):
    conn = get_connection()

    try:
        cursor = conn.cursor()

        cursor.execute(
            """
            SELECT id, severity, anomalies::text, analysis
            FROM incidents
            WHERE id = %s
            """,
            (incident_id,)
        )

        row = cursor.fetchone()

        if row is None:
            return None

        return {
            "id": row[0],
            "severity": row[1],
            "anomalies": json.loads(row[2]),
            "analysis": row[3]
        }

    finally:
        conn.close()
        
def update_incident_analysis(incident_id, analysis):
    conn = get_connection()

    try:
        cursor = conn.cursor()

        cursor.execute(
            """
            UPDATE incidents
            SET analysis = %s
            WHERE id = %s
            """,
            (analysis, incident_id)
        )

        conn.commit()

    except Exception:
        conn.rollback()
        raise

    finally:
        conn.close()