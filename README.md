# Georgia Tech Course Availability Checker

This script signs in to Georgia Tech BuzzPort, opens Banner registration, searches
for a configured course section, and reports whether the section contains a
`status-full` indicator.

## Requirements

- Python 3.9 or newer
- Google Chrome
- A Georgia Tech account with access to BuzzPort and Banner
- Duo access for multifactor authentication

Install the Python dependencies:

```powershell
py -m pip install selenium python-dotenv requests
```

Recent Selenium versions normally manage the matching ChromeDriver automatically.
The included `geckodriver.exe` is for Firefox and is not used by `main.py`.

## Configuration

Create a `.env` file in the repository root:

```dotenv
user=your_gt_username
passw=your_gt_password
course_id=7643
section_id=990833
```

- `course_id` is the course number entered into Banner.
- `section_id` is the Banner row's `data-id`, not necessarily the displayed CRN.

The script currently selects **Fall 2026**. Both the displayed term and its Banner
ID (`202602`) are hardcoded in `main.py`; update both when using another term.

`main.py` also contains this Chrome profile option:

```python
options.add_argument("--user-data-dir=/path/to/chrome-profile")
```

Replace the placeholder with a valid, dedicated Chrome profile directory or remove
the line if persistent browser state is not needed. Do not point Selenium at a
profile that is already open in another Chrome process.

## Run

From the repository directory:

```powershell
py main.py
```

Complete the Duo prompt when requested. The script prints whether the configured
section contains the `status-full` marker and leaves the browser open briefly
before exiting.

## Security

`.env` and `cookies.pkl` are excluded by `.gitignore`. They may contain credentials
or authenticated session data and must not be committed or shared. If either file
has ever been committed, removing it from the working tree is not enough: remove it
from Git history and rotate the affected password or sessions.

`find_course.py` is an older, partially commented-out version of the automation and
is also excluded by `.gitignore`.

## Limitations

- Page element IDs and classes are tied to the current BuzzPort/Banner interface
  and may need updating when those sites change.
- The script catches every error while checking `status-full`; a missing row or
  changed page structure may therefore be reported as "not full."
- Automated access should comply with Georgia Tech policies and applicable terms
  of service.
