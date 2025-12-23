from io import StringIO

from dopplersdk import DopplerSDK
from dotenv import load_dotenv
from prefect.blocks.system import Secret
from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    secret_api_key: str


def load_secrets_from_doppler():
    secret_block = Secret.load("doppler-config")
    doppler_config = secret_block.get()
    doppler = DopplerSDK(access_token=doppler_config["access_token"])
    response = doppler.secrets.download(
        config=doppler_config["config"],
        project=doppler_config["project"],
        format="env",
    )
    stream = StringIO(response.text)
    load_dotenv(stream=stream)
