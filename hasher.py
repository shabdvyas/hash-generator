"""Hash Generator — by Shabd Vyas."""
import hashlib, sys

def hash_text(text):
    data = text.encode()
    print("MD5:   ", hashlib.md5(data).hexdigest())
    print("SHA1:  ", hashlib.sha1(data).hexdigest())
    print("SHA256:", hashlib.sha256(data).hexdigest())

def hash_file(path):
    data = open(path, "rb").read()
    print("SHA256:", hashlib.sha256(data).hexdigest())

if __name__ == "__main__":
    if len(sys.argv) >= 3 and sys.argv[1] == "file":
        hash_file(sys.argv[2])
    else:
        hash_text(sys.argv[1] if len(sys.argv) > 1 else "hello")
