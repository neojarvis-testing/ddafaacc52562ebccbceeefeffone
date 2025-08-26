import pytest
from main import RatingAverager


@pytest.fixture(scope="module")
def avg_app():
    app = RatingAverager("TestApp", "")
    yield app
    app.sc.stop()


def test_average_multiple_movies(avg_app):
    data = [
        "Inception,4.5", "Inception,4.0",
        "The Dark Knight,5.0", "The Dark Knight,4.8",
        "Toy Story,3.5", "Toy Story,4.0"
    ]
    rdd = avg_app.sc.parallelize(data)
    result = dict(avg_app.process_data(rdd).collect())
    expected = {
        "Inception": 4.25,
        "The Dark Knight": 4.9,
        "Toy Story": 3.75
    }
    assert result == expected


def test_single_movie_multiple_ratings(avg_app):
    data = ["Titanic,4.7", "Titanic,4.9", "Titanic,4.8"]
    rdd = avg_app.sc.parallelize(data)
    result = dict(avg_app.process_data(rdd).collect())
    expected = {"Titanic": 4.8}
    assert result == expected


def test_movie_with_single_rating(avg_app):
    data = ["Up,4.2"]
    rdd = avg_app.sc.parallelize(data)
    result = dict(avg_app.process_data(rdd).collect())
    expected = {"Up": 4.2}
    assert result == expected


def test_rating_precision_check(avg_app):
    data = ["Frozen,3.0", "Frozen,3.5"]
    rdd = avg_app.sc.parallelize(data)
    result = dict(avg_app.process_data(rdd).collect())
    expected = {"Frozen": 3.25}
    assert result == expected


def test_empty_rdd(avg_app):
    rdd = avg_app.sc.parallelize([])
    result = avg_app.process_data(rdd).collect()
    assert result == []
