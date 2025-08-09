from neo4j import GraphDatabase, Driver
from settings import db_settings
from typing import Generator

URI = db_settings.uri
AUTH = (db_settings.username, db_settings.password)

def get_driver() -> Generator:
    """This function yields a Neo4j driver instance for use in the application."""
    _driver: Driver = GraphDatabase.driver(URI, auth=AUTH)
    try:
        yield _driver
    finally:
        _driver.close()

def verify_connection() -> None:
    """Verify the connection to the Neo4j database."""
    with GraphDatabase.driver(URI, auth=AUTH) as driver:
        driver.verify_connectivity()
