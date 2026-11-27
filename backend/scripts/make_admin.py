"""
Promotes an existing user to admin. Needed once, because the admin panel itself requires
an admin to promote anyone else.

Usage (from the backend/ folder, with .env configured):
    python -m scripts.make_admin you@example.com
"""
import asyncio
import sys

from motor.motor_asyncio import AsyncIOMotorClient

from app.core.config import settings


async def main(email: str) -> None:
    client = AsyncIOMotorClient(settings.MONGODB_URI)
    result = await client[settings.MONGODB_DB_NAME]["users"].update_one(
        {"email": email.lower()}, {"$set": {"role": "admin"}}
    )
    if result.matched_count == 0:
        print(f"No user found with email {email}. Sign up and verify the account first.")
        sys.exit(1)
    print(f"{email} is now an admin.")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: python -m scripts.make_admin <email>")
        sys.exit(1)
    asyncio.run(main(sys.argv[1]))
