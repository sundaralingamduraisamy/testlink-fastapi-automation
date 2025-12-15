from testlink import TestLinkHelper
from testlink.testlinkapi import TestlinkAPIClient

# ---------------- CONFIG ----------------
TESTLINK_URL = "http://localhost:8090/lib/api/xmlrpc/v1/xmlrpc.php"
DEV_KEY = "35b5ee64c4deb1f7377b0627010caa92"

PROJECT_ID = 1
SUITE_ID = 6   # <-- THIS IS THE KEY FIX
AUTHOR = "admin"

# ---------------- CONNECT ----------------
helper = TestLinkHelper(TESTLINK_URL, DEV_KEY)
tlc = helper.connect(TestlinkAPIClient)

print("CONNECTED SUCCESSFULLY")

# ---------------- CREATE TEST CASE ----------------
tc = tlc.createTestCase(
    testprojectid=PROJECT_ID,
    testsuiteid=SUITE_ID,
    testcasename="Login with valid credentials (API)",
    authorlogin=AUTHOR,
    summary="Verify that user can log in with valid credentials",
    steps=[
        {
            'step_number': 1,
            'actions': 'Open the login page',
            'expected_results': 'Login page is displayed',
            'execution_type': 1
        },
        {
            'step_number': 2,
            'actions': 'Enter valid username and password and click Login',
            'expected_results': 'User is logged in successfully',
            'execution_type': 1
        }
    ]
)

print("TEST CASE CREATED SUCCESSFULLY")
print(tc)
