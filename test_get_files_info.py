from functions.get_files_info import get_files_info


res1 = get_files_info("calculator", ".")
res2 = get_files_info("calculator", "pkg")
res3 = get_files_info("calculator", "/bin")
res4 = get_files_info("calculator", "../")

print(f"Result for current directory: \n {res1} \n")
print(f"Result for 'pkg' directory: \n {res2} \n")
print(f"Result for '/bin' directory: \n {res3} \n")
print(f"Result for '../' directory: \n {res4} \n")