import random
import string


class Codec:
    PREFIX = "http://tinyurl.com/"
    ALPHABET = string.ascii_letters + string.digits

    def __init__(self):
        self.code_to_url = {}
        self.url_to_code = {}

    def encode(self, longUrl: str) -> str:
        """Encodes a URL to a shortened URL."""
        if longUrl not in self.url_to_code:
            code = ''.join(random.choices(self.ALPHABET, k=6))
            while code in self.code_to_url:  # retry on the (rare) collision
                code = ''.join(random.choices(self.ALPHABET, k=6))
            self.code_to_url[code] = longUrl
            self.url_to_code[longUrl] = code
        return self.PREFIX + self.url_to_code[longUrl]

    def decode(self, shortUrl: str) -> str:
        """Decodes a shortened URL to its original URL."""
        return self.code_to_url[shortUrl[len(self.PREFIX):]]


# Your Codec object will be instantiated and called as such:
# codec = Codec()
# codec.decode(codec.encode(url))
