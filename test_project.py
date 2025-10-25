from project import greet_user, get_time, tell_joke

def test_greet_user():
    assert greet_user("Zeenat") == "Hello, Zeenat! Welcome to FriendlyChatBot."

def test_get_time():
    time_str = get_time()
    # Check if it contains "Current time is"
    assert "Current time is" in time_str

def test_tell_joke():
    joke = tell_joke()
    # Joke should be a non-empty string
    assert isinstance(joke, str)
    assert len(joke) > 0
