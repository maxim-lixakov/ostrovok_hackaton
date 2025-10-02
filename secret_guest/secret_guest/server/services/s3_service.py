import logging
import uuid

import boto3
from botocore.exceptions import ClientError

from secret_guest.settings.s3 import S3Settings

logger = logging.getLogger(__name__)


class S3Service:
    def __init__(self, settings: S3Settings):
        self.settings = settings
        self.client = boto3.client(
            "s3",
            aws_access_key_id=settings.access_key_id,
            aws_secret_access_key=settings.secret_access_key,
            region_name=settings.region,
            endpoint_url=settings.endpoint_url,
        )

    async def upload_file(
        self,
        file_content: bytes,
        filename: str,
        content_type: str = "image/jpeg",
    ) -> str:
        """
        Upload a file to S3 and return the URL.

        Args:
            file_content: The file content as bytes
            filename: Original filename (used for extension)
            content_type: MIME type of the file

        Returns:
            The S3 URL of the uploaded file
        """
        try:
            # Generate a unique filename
            file_extension = filename.split(".")[-1] if "." in filename else "jpg"
            unique_filename = f"criteria-photos/{uuid.uuid4()}.{file_extension}"

            # Upload to S3
            self.client.put_object(
                Bucket=self.settings.bucket_name,
                Key=unique_filename,
                Body=file_content,
                ContentType=content_type,
            )

            # Generate the S3 URL
            if self.settings.endpoint_url:
                # For custom S3-compatible services
                s3_url = f"{self.settings.endpoint_url}/{self.settings.bucket_name}/{unique_filename}"
            else:
                # For AWS S3
                s3_url = (
                    f"https://{self.settings.bucket_name}.s3.{self.settings.region}.amazonaws.com/{unique_filename}"
                )

            logger.info(f"Successfully uploaded file to S3: {s3_url}")
            return s3_url

        except ClientError as e:
            logger.error(f"Failed to upload file to S3: {e}")
            raise Exception(f"Failed to upload file to S3: {e}")
        except Exception as e:
            logger.error(f"Unexpected error uploading file to S3: {e}")
            raise Exception(f"Unexpected error uploading file to S3: {e}")

    async def delete_file(self, s3_url: str) -> bool:
        """
        Delete a file from S3 using its URL.

        Args:
            s3_url: The S3 URL of the file to delete

        Returns:
            True if successful, False otherwise
        """
        try:
            # Extract the key from the S3 URL
            if self.settings.endpoint_url:
                # For custom S3-compatible services
                key = s3_url.split(f"{self.settings.bucket_name}/")[-1]
            else:
                # For AWS S3
                key = s3_url.split(f"{self.settings.bucket_name}.s3.{self.settings.region}.amazonaws.com/")[-1]

            self.client.delete_object(
                Bucket=self.settings.bucket_name,
                Key=key,
            )

            logger.info(f"Successfully deleted file from S3: {s3_url}")
            return True

        except ClientError as e:
            logger.error(f"Failed to delete file from S3: {e}")
            return False
        except Exception as e:
            logger.error(f"Unexpected error deleting file from S3: {e}")
            return False
