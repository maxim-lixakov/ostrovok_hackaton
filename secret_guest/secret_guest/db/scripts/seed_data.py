import asyncio
import json
import logging
from datetime import date, datetime
from pathlib import Path

import bcrypt
from sqlalchemy import select
from sqlalchemy.ext.asyncio import (
    AsyncSession,
    async_sessionmaker,
    create_async_engine,
)

from secret_guest.db.models import (
    Booking,
    City,
    Country,
    Criterion,
    CriterionAnswer,
    CriterionAnswerPhoto,
    Hotel,
    Promocode,
    Role,
    User,
    UserRole,
    Visit,
)
from secret_guest.server.settings import ServerAppSettings as Settings

BASE_DIR = Path(__file__).resolve().parent.parent / "seeds"


def load_json(name: str):
    with open(BASE_DIR / f"{name}.json", encoding="utf-8") as f:
        return json.load(f)


def hash_password(password: str) -> str:
    salt = bcrypt.gensalt()
    hashed = bcrypt.hashpw(password.encode(), salt)
    return hashed.decode()


async def get_or_create(session: AsyncSession, model, defaults=None, **kwargs):
    stmt = select(model).filter_by(**kwargs)
    result = await session.execute(stmt)
    instance = result.scalar_one_or_none()
    if instance:
        return instance, False
    params = {**kwargs, **(defaults or {})}
    instance = model(**params)
    session.add(instance)
    await session.flush()
    return instance, True


async def seed_roles(session: AsyncSession):
    for role in load_json("roles"):
        _, created = await get_or_create(session, Role, **role)
        if created:
            logging.info("Created role: %s", role["name"])


async def seed_users(session: AsyncSession):
    for u in load_json("users"):
        user, created = await get_or_create(
            session,
            User,
            email=u["email"],
            defaults=dict(
                password_hash=hash_password(u["password"]),
                first_name=u["first_name"],
                last_name=u["last_name"],
                phone=u["phone"],
                dob=date.fromisoformat(u["dob"]),
                # Django-compatible fields
                username=u["username"],
                is_superuser=u["is_superuser"],
                is_staff=u["is_staff"],
                is_active=u["is_active"],
                date_joined=datetime(2025, 1, 1, 0, 0, 0),
            ),
        )
        if created:
            logging.info("Created user: %s", u["email"])

        role_stmt = select(Role).where(Role.name == u["role"])
        role = (await session.execute(role_stmt)).scalar_one()
        _, rel_created = await get_or_create(
            session,
            UserRole,
            user_id=user.id,
            role_id=role.id,
        )
        if rel_created:
            logging.info("Assigned role %s to %s", role.name, user.email)


async def seed_countries(session: AsyncSession):
    for c in load_json("countries"):
        _, created = await get_or_create(
            session,
            Country,
            code=c["code"],
            defaults={"name": c["name"]},
        )
        if created:
            logging.info("Created country %s", c["name"])


async def seed_cities(session: AsyncSession):
    for city in load_json("cities"):
        country_stmt = select(Country).where(Country.code == city["country_code"])  # noqa: E501
        country = (await session.execute(country_stmt)).scalar_one()

        _, created = await get_or_create(
            session,
            City,
            name=city["name"],
            country_id=country.id,
        )
        if created:
            logging.info("Created city %s (%s)", city["name"], country.name)


async def seed_hotels(session: AsyncSession):
    for h in load_json("hotels"):
        country_stmt = select(Country).where(Country.code == h["country_code"])
        country = (await session.execute(country_stmt)).scalar_one()

        city_stmt = select(City).where(
            City.name == h["city_name"],
            City.country_id == country.id,
        )
        city = (await session.execute(city_stmt)).scalar_one()

        _, created = await get_or_create(
            session,
            Hotel,
            name=h["name"],
            defaults=dict(rating=h["rating"], url=h["url"], city_id=city.id),
        )
        if created:
            logging.info("Created hotel: %s", h["name"])


async def seed_criteria(session: AsyncSession):
    for c in load_json("criteria"):
        # Extract only the fields that exist in the Criterion model
        criterion_data = {
            "name": c["name"],
            "description": c.get("description"),
        }
        _, created = await get_or_create(
            session,
            Criterion,
            name=c["name"],
            defaults=criterion_data,
        )
        if created:
            logging.info("Created criteria: %s", c["name"])


async def seed_promocodes(session: AsyncSession):
    for p in load_json("promocodes"):
        # Map the seed data fields to the model fields
        promocode_data = {
            "code": p["code"],
            "description": p.get("description", ""),
            "expiration_date": date.fromisoformat(p["valid_until"]),
            "discount_rate": p["discount_percent"],
        }
        _, created = await get_or_create(
            session,
            Promocode,
            code=p["code"],
            defaults=promocode_data,
        )
        if created:
            logging.info("Created promocode: %s", p["code"])


async def seed_bookings(session: AsyncSession):
    for i, b in enumerate(load_json("bookings")):
        user_stmt = select(User).where(User.email == b["user_email"])
        user_result = await session.execute(user_stmt)
        user = user_result.scalar_one_or_none()
        if user is None:
            logging.error("User not found: %s", b["user_email"])
            # List available users for debugging
            all_users_stmt = select(User.email)
            all_users_result = await session.execute(all_users_stmt)
            all_users = all_users_result.scalars().all()
            logging.error("Available users: %s", all_users[:10])
            raise Exception(f"User not found: {b['user_email']}")

        hotel_stmt = select(Hotel).where(Hotel.name == b["hotel_name"])
        hotel_result = await session.execute(hotel_stmt)
        hotel = hotel_result.scalar_one_or_none()

        if hotel is None:
            logging.error("Hotel not found: %s", b["hotel_name"])
            # List available hotels for debugging
            all_hotels_stmt = select(Hotel.name)
            all_hotels_result = await session.execute(all_hotels_stmt)
            all_hotels = all_hotels_result.scalars().all()
            logging.error("Available hotels: %s", all_hotels[:10])
            raise Exception(f"Hotel not found: {b['hotel_name']}")

        hotel = hotel

        # Generate a unique booking code
        booking_code = f"BK{i + 1:06d}"

        _, created = await get_or_create(
            session,
            Booking,
            code=booking_code,
            defaults=dict(
                user_id=user.id,
                hotel_id=hotel.id,
                since=date.fromisoformat(b["check_in"]),
                until=date.fromisoformat(b["check_out"]),
                status=b["status"],
            ),
        )
        if created:
            logging.info("Created booking: %s", booking_code)


async def seed_visits(session: AsyncSession):
    visits_data = load_json("visits")

    for v in visits_data:
        booking_stmt = select(Booking).where(Booking.code == v["booking_code"])
        booking = (await session.execute(booking_stmt)).scalar_one()

        visit, created = await get_or_create(
            session,
            Visit,
            booking_id=booking.id,
            defaults=dict(status=v["status"]),
        )
        if created:
            logging.info("Created visit for booking %s", v["booking_code"])
        else:
            if visit.status != v["status"]:
                visit.status = v["status"]
                logging.info("Updated visit %s status to %s", visit.id, v["status"])  # noqa: E501


async def seed_criteria_answers(session: AsyncSession):
    for r in load_json("criteria_answers"):
        # Always use booking code to find visit (more reliable than visit_id)
        if "booking_code" in r:
            # Use booking code
            booking_stmt = select(Booking).where(Booking.code == r["booking_code"])  # noqa: E501
            booking = (await session.execute(booking_stmt)).scalar_one()

            visit_stmt = select(Visit).where(Visit.booking_id == booking.id)  # noqa: E501
            visit = (await session.execute(visit_stmt)).scalar_one()
        else:
            # For old format without booking_code, skip this entry
            logging.warning("Skipping criteria answer without booking_code: %s", r)  # noqa: E501
            continue

        criterion_stmt = select(Criterion).where(Criterion.id == r["criterion_id"])  # noqa: E501
        criterion = (await session.execute(criterion_stmt)).scalar_one()

        # Extract only the fields that exist in the CriterionAnswer model
        answer_data = {
            "rate": r.get("rate"),
            "comment": r.get("comment"),
        }

        criterion_answer, criterion_answer_created = await get_or_create(
            session,
            CriterionAnswer,
            visit_id=visit.id,
            criterion_id=criterion.id,
            defaults=answer_data,
        )
        if criterion_answer_created:
            logging.info(
                "Created criterion_answer for visit %s (criterion=%s)",
                visit.id,
                criterion.name,
            )

        for photo in r.get("photos", []):
            _, ph_created = await get_or_create(
                session,
                CriterionAnswerPhoto,
                criterion_answer_id=criterion_answer.id,
                s3_url=photo["s3_url"],
            )
            if ph_created:
                logging.info(
                    "Added photo %s for criterion_answer %s",
                    photo["s3_url"],
                    criterion_answer.id,
                )


async def main():
    settings = Settings()
    logging.basicConfig(level=settings.logging.level, format=settings.logging.format)  # noqa: E501

    engine = create_async_engine(settings.database.url)
    SessionLocal = async_sessionmaker(
        engine,
        class_=AsyncSession,
        expire_on_commit=False,
    )

    async with SessionLocal() as session:
        result = await session.execute(select(User).limit(1))
        user_exists = result.scalar_one_or_none() is not None
        if user_exists:
            logging.info(
                "Database already seeded, but forcing reload of visits and "
                "criteria answers..."  # noqa: E501
            )
            # Clear existing criteria answers and visits to force reload
            from sqlalchemy import delete

            await session.execute(delete(CriterionAnswer))
            await session.execute(delete(Visit))
            await session.commit()

            # Reload visits and criteria answers
            await seed_visits(session)
            await session.commit()
            await seed_criteria_answers(session)
            await session.commit()
            logging.info("Visits and criteria answers reloaded successfully!")
            return

        logging.info("Starting database seeding...")

        await seed_roles(session)
        await seed_users(session)
        await seed_countries(session)
        await seed_cities(session)
        await seed_hotels(session)
        await seed_criteria(session)
        await seed_promocodes(session)
        await seed_bookings(session)
        await seed_visits(session)
        await seed_criteria_answers(session)
        await session.commit()


if __name__ == "__main__":
    asyncio.run(main())
