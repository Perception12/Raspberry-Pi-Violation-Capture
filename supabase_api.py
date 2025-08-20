# /home/tcs/tcs-env/bin

from supabase import create_client, Client
import os
import uuid
from dotenv import load_dotenv

load_dotenv()

# Supabase credentials
url: str = os.getenv("SUPABASE_URL")
key: str = os.getenv("SUPABASE_KEY")
supabase: Client = create_client(url, key)

def upload_to_supabase(local_file_path, cam_id=1, timestamp=None):
    """
    Uploads image to Supabase Storage and logs metadata in 'violations' table.
    """
    try:
        filename = os.path.basename(local_file_path)
        unique_id = uuid.uuid4().hex
        upload_path = f"public/violations/{unique_id}_{filename}"

        with open(local_file_path, "rb") as file:
            supabase.storage.from_("violation-images").upload(upload_path, file)

        image_url = supabase.storage.from_("violation-images").get_public_url(upload_path)

        response = supabase.table("violations").insert({
            "plate_number": "ABC123XY",  # Replace with actual detection in future
            "location": "Intersection A" if cam_id == 1 else "Intersection B",
            "image_url": image_url,
            "cam_id": cam_id
        }).execute()

        return response.data

    except Exception as e:
        print(f"[Supabase] Upload or DB insert failed: {e}")
        return None


# from supabase import create_client, Client
# import os
# from dotenv import load_dotenv

# load_dotenv()  # Load environment variables from .env file

# # Retrieve Supabase credentials from environment variables
# url: str = os.getenv("SUPABASE_URL")
# key: str = os.getenv("SUPABASE_KEY")
# # Create a Supabase client instance
# supabase: Client = create_client(url, key)


# def upload_to_supabase(local_file_path, cam_id=1):
#     """
#     Uploads an image file to Supabase Storage and inserts a record into the 'violations' table.

#     Args:
#         local_file_path (str): Path to the local image file.
#         cam_id (int, optional): Camera ID. Defaults to 1.

#     Returns:
#         dict or None: Response data from Supabase if successful, None otherwise.
#     """
#     try:
#         filename = os.path.basename(local_file_path)  # Extract the filename from the path
#         with open(local_file_path, "rb") as file:
#             # Upload the file to the 'violation-images' bucket in Supabase Storage
#             upload_path = f"public/{filename}"
#             supabase.storage.from_(
#                 "violation-images").upload(upload_path, file)

#         # Get the public URL of the uploaded image
#         image_url = supabase.storage.from_(
#             "violation-images").get_public_url(upload_path)
        
#         # Insert a new record into the 'violations' table with image and metadata
#         response = supabase.table("violations").insert({
#             "plate_number": "ABC123XY",  # Placeholder plate number
#             "location": "Intersection A" if cam_id == 1 else "Intersection B",
#             "image_url": image_url,
#             "cam_id": cam_id
#         }).execute()

#         return response.data

#     except Exception as e:
#         # Print error message if upload or database write fails
#         print(f"[Supabase] Upload or DB write failed: {e}")
#         return None
