import aiosqlite
import asyncio

DB_FILE = "readings.db"

async def migrate():
    async with aiosqlite.connect(DB_FILE) as db:
        # Get list of columns in readings table
        async with db.execute("PRAGMA table_info(readings)") as cursor:
            columns = [row[1] async for row in cursor]

        print("Current columns:", columns)

        # Add temperature column if missing
        if "temperature" not in columns:
            print("➕ Adding temperature column...")
            await db.execute("ALTER TABLE readings ADD COLUMN temperature REAL")

        # Add humidity column if missing
        if "humidity" not in columns:
            print("➕ Adding humidity column...")
            await db.execute("ALTER TABLE readings ADD COLUMN humidity REAL")

        await db.commit()
        print("✅ Migration complete")

if __name__ == "__main__":
    asyncio.run(migrate())
