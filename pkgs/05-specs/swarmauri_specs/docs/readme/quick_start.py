from swarmauri_specs.certs import SubjectSpec

subject: SubjectSpec = {"CN": "example.org"}
print(subject["CN"])
