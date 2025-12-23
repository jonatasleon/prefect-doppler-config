from prefect import flow

from settings import load_secrets_from_doppler, Settings


@flow
def my_flow():
    load_secrets_from_doppler()
    settings = Settings()
    print(settings.secret_api_key)


if __name__ == "__main__":
    my_flow()
