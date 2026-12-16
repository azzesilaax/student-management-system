import unittest
from api import create_app


class TestStudentAPI(unittest.TestCase):
    def setUp(self):
        self.client = create_app().test_client()
        self.student = {'student_id': 101, 'name': 'Ali', 'email': 'ali@example.com'}

    def add(self):
        return self.client.post('/students', json=self.student)

    def test_post(self):
        response = self.add()
        self.assertEqual(response.status_code, 201)
        self.assertEqual(response.get_json(), self.student)

    def test_get(self):
        self.add()
        self.assertEqual(self.client.get('/students').get_json(), [self.student])
        self.assertEqual(self.client.get('/students/101').get_json(), self.student)

    def test_put(self):
        self.add()
        response = self.client.put('/students/101', json={'name': 'Ayse', 'email': 'ayse@example.com'})
        self.assertEqual(response.status_code, 200)
        self.assertEqual(self.client.get('/students/101').get_json()['name'], 'Ayse')

    def test_delete(self):
        self.add()
        self.assertEqual(self.client.delete('/students/101').status_code, 204)
        self.assertEqual(self.client.get('/students/101').status_code, 404)

    def test_duplicate(self):
        self.add()
        self.assertEqual(self.add().status_code, 409)

    def test_invalid_input(self):
        self.assertEqual(self.client.post('/students', json={}).status_code, 400)

    def test_missing_student(self):
        self.assertEqual(self.client.get('/students/999').status_code, 404)
        self.assertEqual(self.client.put('/students/999', json=self.student).status_code, 404)
        self.assertEqual(self.client.delete('/students/999').status_code, 404)
