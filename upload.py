import os                                                                          # tool for reading environment variables
from azure.storage.blob import BlobServiceClient                                   # Azure storage client
conn = os.environ["AZURE_STORAGE_CONNECTION_STRING"]                               # read the connection string saved on your computer
service = BlobServiceClient.from_connection_string(conn)                           # connect to your storage account
container = service.get_container_client("processed")                              # choose the processed container
with open("data/processed/shot_summary_18245.parquet", "rb") as f:                 # open the local results file
    container.upload_blob(name="shot_summary_18245.parquet", data=f, overwrite=True)  # upload it, replacing any old copy
print("Uploaded shot_summary_18245.parquet")                                       # confirm the upload