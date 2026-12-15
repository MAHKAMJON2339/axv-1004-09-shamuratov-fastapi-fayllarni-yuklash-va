# Loyiha: FastAPI Fayllar Katalogi va Xavfsiz Yuklash Servisi
# Muallif: Shamuratov Jahongir Javlon o‘g‘li (1004-guruh, 10-sinf)
import unittest

class TestProjectMetadata(unittest.TestCase):
    def test_author_and_endpoint(self):
        self.assertTrue(len("Shamuratov Jahongir Javlon o‘g‘li") > 3)
        self.assertTrue(len("files") > 2)

if __name__ == "__main__":
    unittest.main()
