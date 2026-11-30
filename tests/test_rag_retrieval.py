from app.rag.retriever import retrieve_documents

def test_wfh_policy_retrieval():

    results = retrieve_documents(
        "work from home policy",
        user_role="employee",
    )

    assert results

    assert (
        results[0]["document"]
        == "work_from_home.txt"
    )


def test_expense_policy_retrieval():

    results = retrieve_documents(
        "expense reimbursement policy",
        user_role="employee",
    )

    assert results

    assert (
        results[0]["document"]
        == "expense_policy.txt"
    )


def test_leave_policy_retrieval():

    results = retrieve_documents(
        "annual leave policy",
        user_role="employee",
    )

    assert results

    assert (
        results[0]["document"]
        == "leave_policy.txt"
    )


def test_unknown_topic_returns_no_results():

    results = retrieve_documents(
        "quantum astrophysics nebula",
        user_role="employee",
    )

    assert results == []