---
title: A small test opens no network connection, database, file, subprocess, server or browser, and a test that opens one carries the size marker the project's runner filters on
rule_id: TST-64
domain: tests
step: [design, test]
applies_to: [tests]
triggers: ['\b(socket|connect|urlopen|Dial|DialContext|TcpStream::connect|getConnection|create_engine|sql[.]Open)\(|\bhttptest[.]NewServer\(|\bfetch\(', '\b(open|fopen|os[.](Open|Create|ReadFile|WriteFile)|File::(open|create)|Files[.](read\w*|write\w*|newBufferedReader))\(|\bnew\s+File(Reader|Writer|InputStream|OutputStream)\(', '\b(subprocess[.]\w+|Popen|ProcessBuilder|exec[.]Command|Command::new|child_process[.]\w+)\(|[.]launch\(']
scope: file
check_kind: semantic
severity_default: minor
---

# A small test opens no network connection, database, file, subprocess, server or browser, and a test that opens one carries the size marker the project's runner filters on

## Thesis
A small test runs in one process and opens no network connection, database, file, subprocess, server or browser. A test that opens one of them carries the size marker, tag or attribute that the project's test runner filters on, or sits in the suite the routine run excludes, so the run after each change can leave it out.

## Rationale
A test size definition used at scale forbids network access, a database, the file system, multiple threads and sleep statements in a small test, and allows a medium test the network of the local machine only. A build tool's test size maps to a default timeout and an assumed share of memory, unit tests being small, integration tests medium and end-to-end tests large or enormous. A test that runs on a single process and never makes blocking calls can effectively run as fast as the processor allows, while the slower a test suite, the less frequently it is run and the less benefit it provides. Keeping the tests that touch the database, the network or the file system apart lets a fast set of tests run whenever a change is made.

## Example
```go
bad:  func TestFetchUser(t *testing.T) {
          srv := httptest.NewServer(userHandler); defer srv.Close()
          if u, err := FetchUser(srv.URL, 1); err != nil || u.Name != "Ada" { t.Fatal(u, err) }
      }
good: func TestFetchUser(t *testing.T) {
          if testing.Short() { t.Skip("medium: starts a local HTTP server") }
          srv := httptest.NewServer(userHandler); defer srv.Close()
          if u, err := FetchUser(srv.URL, 1); err != nil || u.Name != "Ada" { t.Fatal(u, err) }
      }
```

## Limits
An in-memory stand-in, such as a fake file system or an in-memory store of the project's own, opens none of these resources and keeps the test small; a test against in-memory data structures runs about fifty times faster, by one author's figure with no stated measurement, than one that writes to a database to set up its fixture and reads it to verify the outcome. One practitioner keeps a database or a file inside a unit test where talking to it is stable and fast enough; the rule then still asks for the marker, so the size the runner filters on states what the test opens. Where the runner's filter is off by default, the marker deselects nothing until the routine run passes it.

## Validator
Grep the hunk for network, database, file, process, server and browser calls in test code, and for test helpers or fixtures that make them. Open the test file and the project's test configuration and note the size markers, tags, attributes, short-mode skips or separate suites the runner filters on. Trace whether each test that opens a resource carries that marker or sits in the excluded suite. Validator question: **Does the change add or edit a test that opens a network connection, database, file, subprocess, server or browser, and that carries no size marker the project's runner filters on and sits outside any suite the routine run excludes?** Yes → flag.

## Finding output
When the validator answers yes, the finder emits one finding (`rule_id: TST-64`, severity minor, `file`, `symbol`, `code` = the line that opens the resource quoted verbatim from the diff, `fix` = the resource replaced by an in-memory stand-in, or the test given the project's size marker, in the file's language, `rationale` = the resource the test opens and how it keeps the test out of the small, fast run).
