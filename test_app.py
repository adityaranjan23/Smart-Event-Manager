from app import app

def test_home_page():
    # Create a simulated web client
    client = app.test_client()
    
    # Simulate a user visiting the home page
    response = client.get('/')
    
    # Assert that the page loads successfully (HTTP 200 OK)
    assert response.status_code == 200