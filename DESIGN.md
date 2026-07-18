# Task 5 – System Design

## Architecture

```
                           Hospital Partner
                                   |
                                   |
                        Upload WSI (1–5 GB)
                                   |
                                   |
                      React Frontend (Upload UI)
                                   |
                    Request Pre-Signed Upload URL
                                   |
                                   v
                      Backend API (FastAPI)
                                   |
                    Generate Pre-Signed S3 URL
                                   |
                                   v
                  Amazon S3 Multipart Upload
                    (Resume & Retry Failed Chunks)
                                   |
                        S3 Upload Complete Event
                                   |
                                   v
                              Amazon SQS
                                   |
                                   v
               Processing Service (AWS Lambda / ECS)
                 - Validate uploaded file
                 - Extract metadata
                 - Generate thumbnails
                 - Trigger AI inference
                                   |
              +--------------------+--------------------+
              |                                         |
              v                                         v
   Amazon RDS (PostgreSQL)                    Amazon S3
   - Batch metadata                           - Original WSI files
   - Upload status                            - Processed images
   - Processing results                       - Thumbnails
              |
              v
      Amazon CloudWatch
      - Logs
      - Metrics
      - Alerts
```

## Solution

To support Whole Slide Imaging (WSI), I would choose **AWS** because it provides scalable storage, reliable upload capabilities, and managed services for processing large medical images.

The frontend first requests a **pre-signed Amazon S3 URL** from the backend. Hospital users then upload the 1–5 GB WSI file directly to **Amazon S3** using **Multipart Upload**. Uploading directly to S3 avoids sending large files through the application server, reducing backend load and improving scalability.

Since hospital internet connections may be unreliable, **Multipart Upload** splits the file into smaller chunks. If the connection is interrupted, only the failed chunks need to be retried rather than restarting the entire upload. The frontend displays upload progress, supports automatic retry with exponential backoff, and allows uploads to resume.

After a successful upload, **Amazon S3 Event Notifications** publish a message to **Amazon SQS**. A processing service running on **AWS Lambda** (or **Amazon ECS** for CPU-intensive workloads) consumes the message, validates the uploaded file, extracts metadata, generates thumbnails, and starts the AI inference pipeline. Metadata, upload status, and processing results are stored in **Amazon RDS (PostgreSQL)**, while the original WSI files remain securely stored in Amazon S3. **Amazon CloudWatch** provides centralized logging, monitoring, and alerting.

To avoid unnecessary storage costs, an **S3 Lifecycle Rule** automatically removes incomplete multipart uploads after a configured period.

## Freelance Delegation

If part of this pipeline were delegated to a freelance developer, I would assign the frontend upload module.

### Task Brief

- Implement multipart uploads using pre-signed S3 URLs.
- Display upload progress.
- Support pause and resume functionality.
- Automatically retry failed upload chunks.
- Show clear error messages for upload failures.
- Integrate with the backend upload API.

### Acceptance Criteria

- Successfully upload WSI files up to **5 GB**.
- Resume interrupted uploads without restarting.
- Retry failed chunks automatically.
- Display accurate upload progress.
- Successfully notify the backend after upload completion.