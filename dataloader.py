import polars as pl
from pathlib import Path


class DataLoader:
    def __init__(self, data_path):
        self.data_path = Path(data_path)

    def load_products(self):
        df = pl.read_parquet(self.data_path.joinpath('products.parquet'))
        df = df.with_columns(
            pl.col("created_at").str.to_date(format="%Y-%m-%d", strict=False),
            pl.col("updated_at").str.to_date(format="%Y-%m-%d", strict=False)
        )
        return df

    def load_attributes(self):
        return pl.read_parquet(self.data_path.joinpath('attributes.parquet'))

    def load_reviews(self):
        return pl.read_parquet(self.data_path.joinpath('reviews.parquet'))

    def load_embeddings(self):
        return pl.read_parquet(self.data_path.joinpath('embeddings.parquet'))

    def load_users(self):
        df = pl.read_parquet(self.data_path.joinpath('users.parquet'))
        df = df.with_columns(
            pl.col("age").cast(pl.Int64, strict=False)
        )
        return df

    def load_log(self):
        df = pl.read_parquet(self.data_path.joinpath('log.parquet'))
        df = df.with_columns(
            pl.col("event_time").str.to_datetime(format="%Y-%m-%d %H:%M:%S%.f", strict=False)
        )
        return df
