import cv2

print("cv2.__version__:", cv2.__version__)
print("cv2.data:", hasattr(cv2, "data"))
print("dir(cv2):", dir(cv2))

# Test if CascadeClassifier exists
try:
    from cv2 import CascadeClassifier
    print("CascadeClassifier found!")
except ImportError as e:
    print("ERROR:", e)

# Test for cv2.face
try:
    import cv2.face
    print("cv2.face found!")
except ImportError as e:
    print("cv2.face not found:", e)
