import unittest
from app import create_app, db

class RoutesTestCase(unittest.TestCase):
    def setUp(self):
        self.app = create_app('testing')
        self.client = self.app.test_client()
        self.ctx = self.app.app_context(); self.ctx.push()
        db.create_all()

    def tearDown(self):
        db.session.remove(); db.drop_all(); self.ctx.pop()

    def test_index_access(self):
        
        resp = self.client.get('/')
        self.assertEqual(resp.status_code, 302) 
        self.assertIn('/auth/login', resp.headers['Location'])
        
    def test_juegos_requires_login(self):
      
        resp = self.client.get('/juegos') 
        self.assertEqual(resp.status_code, 302)
        self.assertIn('/auth/login', resp.headers['Location'])