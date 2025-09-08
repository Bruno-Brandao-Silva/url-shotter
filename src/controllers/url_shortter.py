from src.database.sqlite import get_db_connection
import uuid


class URLShortenerController:
    db = get_db_connection()

    @staticmethod
    def shorten_url(original_url: str) -> dict:
        short_code = str(uuid.uuid4())[:8]
        cursor = URLShortenerController.db.cursor()
        cursor.execute(
            "INSERT INTO urls (original_url, short_code) VALUES (?, ?)",
            (original_url, short_code),
        )
        URLShortenerController.db.commit()
        return {"original_url": original_url, "short_url": short_code}

    @staticmethod
    def get_url_info(short_code: str) -> dict:
        cursor = URLShortenerController.db.cursor()
        cursor.execute(
            "SELECT id, short_code, original_url, visit_count FROM urls WHERE short_code = ?",
            (short_code,),
        )
        row = cursor.fetchone()
        if row:
            return {
                "id": row[0],
                "short_url": f"/{row[1]}",
                "original_url": row[2],
                "visit_count": row[3],
            }
        raise ValueError("URL not found")

    @staticmethod
    def increment_visit(short_code: str) -> None:
        cursor = URLShortenerController.db.cursor()
        cursor.execute(
            "UPDATE urls SET visit_count = visit_count + 1 WHERE short_code = ?", (short_code,)
        )
        URLShortenerController.db.commit()

    @staticmethod
    def get_target_url(short_code: str) -> str:
        cursor = URLShortenerController.db.cursor()
        cursor.execute(
            "SELECT original_url FROM urls WHERE short_code = ?",
            (short_code,),
        )
        row = cursor.fetchone()
        if row:
            return row[0]
        raise ValueError("URL not found")
