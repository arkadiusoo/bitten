import asyncio
import subprocess
import sys

import pytest

from app.db.session import SessionFactory
from app.repositories.variant_repository import get_variants_list

@pytest.fixture(scope="module", autouse=True)
def prepare_test_database():
    subprocess.run(
        [sys.executable, "-m", "alembic", "upgrade", "head"],
        check=True,
    )

    subprocess.run(
        [sys.executable, "-m", "app.scripts.seed_catalog"],
        check=True,
    )


def test_combined_filters():
    async def check():
        async with SessionFactory() as session:
            variants = await get_variants_list(
                session=session,
                model="iPhone 15",
                storage_gb=128,
                color="Black",
            )

            assert len(variants) == 1
            assert variants[0].model.name == "iPhone 15"
            assert variants[0].storage_gb == 128
            assert variants[0].color == "Black"
            assert variants[0].is_active is True

    asyncio.run(check())

def test_empty_restults():
    async def check():
        async with SessionFactory() as session:
            variants = await get_variants_list(session=session, model="iPhone 67")

            assert len(variants) == 0

    asyncio.run(check())

def test_inactive_variant_is_hidden():
    async def check():
        async with SessionFactory() as session:
            variants = await get_variants_list(
                session=session,
                model="iPhone 16",
                storage_gb=2000,
            )

            assert variants == []

    asyncio.run(check())

def test_variants_ordering():
    async def check():
        async with SessionFactory() as session:
            variants = await get_variants_list(session=session)

            actual_order = [
                (
                    variant.model.name,
                    variant.storage_gb,
                    variant.color,
                    variant.id,
                )
                for variant in variants
            ]

            expected_order = sorted(actual_order)

            assert actual_order == expected_order

    asyncio.run(check())

    