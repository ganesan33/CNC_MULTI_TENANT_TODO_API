import mysql.connector
from mysql.connector import pooling
from app.core.config import Config


class Database:
    """Database connection manager using connection pooling."""
    
    _pool = None
    
    @classmethod
    def initialize(cls):
        """Initialize the database connection pool."""
        if cls._pool is None:
            cls._pool = pooling.MySQLConnectionPool(
                pool_name="mypool",
                pool_size=5,
                host=Config.DB_HOST,
                port=Config.DB_PORT,
                user=Config.DB_USER,
                password=Config.DB_PASSWORD,
                database=Config.DB_NAME
            )
    
    @classmethod
    def get_connection(cls):
        """Get a connection from the pool."""
        if cls._pool is None:
            cls.initialize()
        return cls._pool.get_connection()
    
    @classmethod
    def execute_query(cls, query, params=None, fetch_one=False, fetch_all=False):
        """
        Execute a query with optional parameters.
        
        Args:
            query: SQL query string
            params: tuple of parameters for the query
            fetch_one: whether to fetch one result
            fetch_all: whether to fetch all results
            
        Returns:
            Query results or last inserted id for INSERT statements
        """
        connection = cls.get_connection()
        cursor = connection.cursor(dictionary=True)
        
        try:
            cursor.execute(query, params or ())
            
            if fetch_one:
                result = cursor.fetchone()
            elif fetch_all:
                result = cursor.fetchall()
            else:
                connection.commit()
                result = cursor.lastrowid
            
            return result
        except Exception as e:
            connection.rollback()
            raise e
        finally:
            cursor.close()
            connection.close()
