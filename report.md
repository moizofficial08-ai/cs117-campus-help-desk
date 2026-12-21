# Campus Lab Repair Desk

Abdul Moiz · CS-117 Open-Ended Lab

## 1. Design

The landing page puts repair reporting first. The device tag, room and symptom give staff enough information to find the device and reproduce the issue.

## 2. Browser requests

Chrome returned 200 for the page and stylesheet. The deliberate request for `repair-desk-map.png` returned 404. The server was up because it sent an HTTP response and served the other resources. [Screenshot](evidence/01-network.jpg)

## 3. Data cleaning and SQL

- Trim surrounding spaces. The raw D202 type contains spaces around desktop.
- Standardise the type and status to title case, including LAPTOP, desktop and active.
- Resolve the blank status on the second D203 using the matching complete row, which lists Repair.
- Keep one D203 record. Use device_id as the SQLite primary key to prevent another duplicate. [Screenshot](evidence/02-sqlite.jpg)

**Which devices are waiting for repair?**

| device_id | device_type | assigned_to |
| --- | --- | --- |
| D203 | Printer | Lab A |
| D206 | Desktop | Bilal |
| D207 | Monitor | Lab B |

**How many open repairs are there by device type?**

| device_type | open_repairs |
| --- | --- |
| Desktop | 1 |
| Monitor | 1 |
| Printer | 1 |

**Which spare devices could cover a repair?**

| device_id | device_type | assigned_to |
| --- | --- | --- |
| D205 | Router | Store |

## 4. Backup estimator

Multiple backup copies. [Screenshot](evidence/03-estimator.jpg)

| Case | Inputs in prompt order | Prediction | Observed output |
| --- | --- | --- | --- |
| Normal | 2, 320, 192, 1, 80, 2 | 512 MB of source files. Two copies use 1,024 MB and take 102.40 seconds. Exactly fits. | Space for 2 copies: 1024.00 MB / 102.40 seconds / All copies fit. |
| Invalid and retry | 2, 0, 320, 192, 1, 80, 3 | Reject 0 MB and ask again. Three copies use 1,536 MB, so 1 GB is too small. Time 153.60 seconds. | Enter a positive number. / Space for 3 copies: 1536.00 MB / 153.60 seconds / The requested copies do not fit. |

## 5. Cloud and VM plan

Keep the working SQLite file and exports on the lab PC. Save one dated CSV copy to approved institutional cloud storage (SaaS). Run Linux utilities in a local Ubuntu VM on a fictional copy.

The local drill checked a named viewer on a fictional CSV. Reading succeeded, editing and unlisted access were denied, and removing the grant blocked later reads and edits. The approved cloud service was represented by offline roles. [Screenshot](evidence/05-sharing.jpg)

| Risk | Mitigation |
| --- | --- |
| Wrong recipient | Share with a named viewer, verify the account, then revoke the grant. |
| Outage | Keep a dated export on the approved local drive. |
| Bad export | Open an older export and confirm it imports before relying on it. |

## 6. Problem, improvement and Git

The two D203 rows collided on the device ID. The row with Repair contained the missing fact, so I kept that record and discarded its blank duplicate. Next improvement. Check every incoming device ID against the primary key and log rejected duplicates.

The feature was developed on its own branch and merged locally for testing. The main and feature branches are on the private GitHub repository. The pull request awaits a classmate’s review and merge. [Repository](https://github.com/moizofficial08-ai/cs117-campus-help-desk). [Git history screenshot](evidence/04-git.jpg) [Pull request](https://github.com/moizofficial08-ai/cs117-campus-help-desk/pull/1).

## Optional network diagnosis

Check the same network and campus access rules. Then confirm the serving computer’s LAN IP. Check that its HTTP server is running and listening on the permitted interface and port. Finally inspect the response in Network. A 404 points to the requested path, while a timeout points to connectivity or the listener. Localhost refers to the machine where the browser runs.
