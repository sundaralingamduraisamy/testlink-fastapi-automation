from fastapi import FastAPI
from pydantic import BaseModel
from typing import List

from testlink import TestLinkHelper
from testlink.testlinkapi import TestlinkAPIClient

# ---------------- CONFIG ----------------
TESTLINK_URL = "http://localhost:8090/lib/api/xmlrpc/v1/xmlrpc.php"
DEV_KEY = "35b5ee64c4deb1f7377b0627010caa92"

PROJECT_NAME = "Demo Project"
TESTSUITE_ID = 6        # existing suite ID
AUTHOR = "admin"

# ---------------- FASTAPI APP ----------------
app = FastAPI(title="TestLink Automation API")

# ---------------- MODELS ----------------
class Step(BaseModel):
    step_number: int
    actions: str
    expected_results: str
    execution_type: int = 1


class TestCaseRequest(BaseModel):
    name: str
    summary: str
    steps: List[Step]


class BulkTestCaseRequest(BaseModel):
    testcases: List[TestCaseRequest]

# ---------------- CONNECT TO TESTLINK ----------------
helper = TestLinkHelper(TESTLINK_URL, DEV_KEY)
tlc = helper.connect(TestlinkAPIClient)

# ---------------- ROUTES ----------------
@app.get("/")
def health():
    return {"status": "ok"}


@app.post("/create-testcase")
def create_testcase(req: TestCaseRequest):
    """
    Create ONE test case
    """
    tc = tlc.createTestCase(
        testprojectname=PROJECT_NAME,
        testsuiteid=TESTSUITE_ID,
        testcasename=req.name,
        authorlogin=AUTHOR,
        summary=req.summary,
        steps=[step.dict() for step in req.steps]
    )
    return tc


@app.post("/create-testcases")
def create_multiple_testcases(req: BulkTestCaseRequest):
    """
    Create MULTIPLE test cases
    """
    results = []

    for tc_req in req.testcases:
        tc = tlc.createTestCase(
            testprojectname=PROJECT_NAME,
            testsuiteid=TESTSUITE_ID,
            testcasename=tc_req.name,
            authorlogin=AUTHOR,
            summary=tc_req.summary,
            steps=[step.dict() for step in tc_req.steps]
        )
        results.append(tc)

    return results
