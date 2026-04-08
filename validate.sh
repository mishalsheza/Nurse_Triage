#!/usr/bin/env bash

PING_URL="https://shezza19-nurse-triage-rl-env.hf.space"
HTTP_CODE=$(curl -s -o /dev/null -w "%{http_code}" -X POST -H "Content-Type: application/json" -d '{}' "$PING_URL/reset" --max-time 15)

if [ "$HTTP_CODE" = "200" ]; then
    echo "SUCCESS: The Hugging Face space is live and running!"
else
    echo "STILL BUILDING: Http Code is $HTTP_CODE"
fi
