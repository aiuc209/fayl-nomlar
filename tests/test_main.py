import pytest

def create_thumbnail_names(image_names):
    return [name + "_thumb" for name in image_names]

def test_create_thumbnail_names():
    image_names = ["image1.jpg", "image2.png", "image3.gif"]
    expected_thumbnail_names = ["image1.jpg_thumb", "image2.png_thumb", "image3.gif_thumb"]
    assert create_thumbnail_names(image_names) == expected_thumbnail_names

def test_create_thumbnail_names_empty_list():
    image_names = []
    expected_thumbnail_names = []
    assert create_thumbnail_names(image_names) == expected_thumbnail_names

def test_create_thumbnail_names_single_element():
    image_names = ["image1.jpg"]
    expected_thumbnail_names = ["image1.jpg_thumb"]
    assert create_thumbnail_names(image_names) == expected_thumbnail_names
