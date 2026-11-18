# MALIN — Extraction Service, version 1.0.0

## What is included

The Docker image includes the REST API, Swagger, Ghostscript, Python libraries,
YOLO, CamemBERT, prompts, and all 16 Gemini API keys. You do not need to provide
separate key files, model files, source code, or a Python environment.
Anyone receiving this image can access the included API keys.

Launching the container starts the REST API for this pipeline:
PDF → text/styles and illustration detection → Gemini → exercise classification
→ JSON files.

## Getting started

1. Install and start Docker Desktop on Windows/macOS, or Docker Engine with the
   Compose plugin on Linux. On Windows, use Linux containers.
2. Extract the ZIP into a folder.
3. Open a terminal in that folder and run:

```powershell
docker load -i malin-extraction-1.0.0.tar
docker compose -f compose-distribution.yaml up -d
```

4. Open [Swagger](http://localhost:8000/docs).

An internet connection to Gemini is required to extract exercises.
Local processing uses the CPU; no GPU is required.
The image targets Linux amd64. Docker Desktop can use emulation on ARM
machines, which may make processing slower.

## Using Swagger

1. Open **POST /jobs**, click **Try it out**, and select your PDF.
2. Enter `first_page` and `last_page`, using the PDF's physical page numbers,
   starting at 1. Leave `last_page` empty to process through the last page.
3. Choose `style_mode`, then click **Execute**.
4. Copy the job `id` from the **202 Accepted** response.
5. Open **GET /jobs/{job_id}**, paste that ID, and click **Execute** to check
   progress. Repeat until the status is `succeeded`. Swagger does not
   automatically refresh the initial `queued` response.
6. Use **GET /jobs/{job_id}/result** to download one combined JSON array,
   including the `classification` field for every exercise.
7. Use **GET /jobs/{job_id}/archive** to download a ZIP containing the JSON
   files for each page under their original filenames, the combined JSON,
   and the cropped illustrations.

To download an individual page, use **GET /jobs/{job_id}/files/{filename}**
with a filename such as `page_7.json`. If a job has status `failed`, download
its processing log with **GET /jobs/{job_id}/logs**.

The default limits are 250 MB per PDF, 300 pages, and 2 hours per job.
Jobs are processed one at a time. You can change these limits in
`compose-distribution.yaml`.

## Stopping, restarting, and stored data

```powershell
docker compose -f compose-distribution.yaml stop
docker compose -f compose-distribution.yaml start
docker compose -f compose-distribution.yaml logs -f extraction
```

PDFs, results, and usage counters persist in the Compose project's
`extraction-data` Docker volume. Inside the container, the JSON files for
each page are stored under
`/data/jobs/<job_id>/extraction-classification-out/`. The easiest way to get
them is through Swagger. Do not add `-v` to `docker compose down` if you want
to keep this data.

If port 8000 is already in use, replace the host-side `8000` in
`compose-distribution.yaml` with `8001`, leaving the container port unchanged.
For example: `127.0.0.1:8001:8000`. Run `up -d` again and open
[Swagger on port 8001](http://localhost:8001/docs).

## API keys and quotas

The service enforces a local limit of 20 attempts per key per day, including
retries after errors. Counters persist in the Docker volume and reset at
midnight in the America/Los_Angeles time zone.
Each installation has its own local counters, but all installations use the
same API keys and share the actual quotas enforced by Google.

## Verifying the downloaded files

`SHA256SUMS.txt` lists the SHA-256 checksums of the exported image, Compose
file, and this guide. In PowerShell, calculate the image checksum with:

```powershell
Get-FileHash -Algorithm SHA256 malin-extraction-1.0.0.tar
```

Compare the result with the corresponding entry in `SHA256SUMS.txt`.

## Running without Compose

After loading the image, you can also start the service directly:

```powershell
docker run -d --name malin-extraction --init --platform linux/amd64 -p 127.0.0.1:8000:8000 -v malin-extraction-data:/data malin-extraction:1.0.0
```

Use either Compose or this command, with only one service instance per data
volume. No external API key files or model assets need to be mounted.
