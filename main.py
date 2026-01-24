from dataloader import DataLoader


def main():
    data_loader = DataLoader(data_path='data')

    df_products = data_loader.load_products()
    print(df_products)

    df_attributes = data_loader.load_attributes()
    print(df_attributes)

    df_reviews = data_loader.load_reviews()
    print(df_reviews)

    df_embeddings = data_loader.load_embeddings()
    print(df_embeddings)

    df_users = data_loader.load_users()
    print(df_users)

    df_log = data_loader.load_log()
    print(df_log)


if __name__ == "__main__":
    main()
