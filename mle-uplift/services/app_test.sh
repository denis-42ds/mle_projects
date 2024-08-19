#!/bin/bash

curl -X POST -H "Content-Type: application/json" \
  -d '{"features": [10, 95.49,  0,  1,  1,  1,  0,  0,  0, 0,  1]}' \
  http://localhost:8000/predict
