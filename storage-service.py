from azure.storage.blob import BlobClient, ContainerClient, BlobServiceClient, PublicAccess
from dotenv import load_dotenv
import os

load_dotenv()

connection_string = os.getenv("AZURE_STORAGE_CONNECTION_STRING")

def upload_file_blob_client(container_name: str):
    blob_client = BlobClient.from_connection_string(connection_string, container_name, "arquivo.txt")

    # Upload de um arquivo para o blob
    with open("arquivo.txt", "rb") as data:
        blob_client.upload_blob(data)
        print("Arquivo enviado com sucesso!")

    # Download do blob
    with open("downloaded_file.txt", "wb") as download_file:
        download_file.write(blob_client.download_blob().readall())
        print("Arquivo baixado com sucesso!")

def admin_containers(operation: str):
    # Conexão com o contêiner
    container_client = ContainerClient.from_connection_string(
        conn_str=connection_string,
        container_name="hsouza-container"
    )

    if operation == "list":
        # Listar todos os blobs no contêiner
        print("Blobs no contêiner:")
        for blob in container_client.list_blobs():
            print(blob.name)

    elif operation == "create":
        # Criar um contêiner (se ele não existir)
        container_client.create_container()
        print("Contêiner criado com sucesso!")

    elif operation == "delete":
        # Excluir um contêiner
        container_client.delete_container()
        print("Contêiner excluído com sucesso!")


def service_blob(container_name: str):
    blob_service_client = BlobServiceClient.from_connection_string(conn_str=connection_string)

    container_client = blob_service_client.get_container_client(container_name)

    properties = container_client.get_container_properties()
    print(f"Nível de acesso atual: {properties['public_access']}")

    # Alterar o nível de acesso para "Blob (Anonymous Access)"
    container_client.set_container_access_policy(public_access=PublicAccess.Blob, signed_identifiers={})

    print(f"O nível de acesso do contêiner '{container_name}' foi alterado para 'Blob'.")

# Exemplos de chamada (descomente para executar)
#admin_containers("create")
#upload_file_blob_client("hsouza-container")
service_blob("hsouza-container")