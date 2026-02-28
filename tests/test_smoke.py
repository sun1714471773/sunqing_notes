from framework.assertions import assert_status, assert_equal

def test_status_ok(client):
    resp, elapsed = client.get("/status/200")
    assert_status(resp.status_code, 200)

def test_post_json(client):
    payload = {"foo": "bar", "count": 2}
    resp, _ = client.post("/post", json_body=payload)
    assert_status(resp.status_code, 200)
    body = resp.json()
    assert_equal(body["json"]["foo"], "bar")
