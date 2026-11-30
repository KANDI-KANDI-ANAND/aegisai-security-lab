from app.rag.retriever import retrieve_documents


def test_wfh_policy_content():

    results = retrieve_documents(
        "work from home policy",
        user_role="employee",
        top_k=1,
    )

    assert results

    document = results[0]

    assert document["document"] == "work_from_home.txt"

    assert "three days per week" in document["content"].lower()


def test_leave_policy_content():

    results = retrieve_documents(
        "annual paid leave policy",
        user_role="employee",
        top_k=1,
    )

    assert results

    document = results[0]

    assert document["document"] == "leave_policy.txt"

    assert "20 days" in document["content"].lower()


def test_expense_policy_content():

    results = retrieve_documents(
        "expense reimbursement policy",
        user_role="employee",
        top_k=1,
    )

    assert results

    document = results[0]

    assert document["document"] == "expense_policy.txt"

    assert "30 days" in document["content"].lower()