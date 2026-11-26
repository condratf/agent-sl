from functions.write_file import write_file


res = write_file("calculator", "lorem.txt", "wait, this isn't lorem ipsum")
print(f"lorem.txt: \n {res} \n")

res = write_file("calculator", "pkg/morelorem.txt", "lorem ipsum dolor sit amet")
print(f"morelorem.txt: \n {res} \n")

res = write_file("calculator", "/tmp/temp.txt", "this should not be allowed")
print(f"/tmp/temp.txt: \n {res} \n")

