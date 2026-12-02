# Claude Gateway

A small FastAPI service for inspecting Claude API requests during local development. `POST /v1/messages` logs selected headers and the full JSON body to the terminal, then returns a fixed HTTP 400 response.

## Run locally

```sh
python -m pip install -r requirements.txt
python -m uvicorn main:app --reload
```

Open `http://127.0.0.1:8000/docs` to try the endpoint with a sample JSON object.
