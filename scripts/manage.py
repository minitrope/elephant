import subprocess
import random
import datetime
import pathlib

NOW = datetime.datetime.now()
NUMBER_OF_DATES = 426

def run(cmd, env=None):
    subprocess.run(cmd, shell=True, check=True, env=env)

def get_text(path):
    if path == _PYTHON_PATH:
        return f"""
        #{datetime.datetime.now()}
        __version__ = "1.0.0"
        """
    elif path == _JS_PATH:
        return f"""
        //{datetime.datetime.now()}
        var version = "1.0.0"
        """

def get_message(path):
    if path == _PYTHON_PATH:
        return random.choice(_ACTION) + ' ' + random.choice(_PYTHON)
    elif path == _JS_PATH:
        return random.choice(_ACTION) + ' ' + random.choice(_TESTS)


def get_dates(n=10):
    dates = []

    first_wednesday = None
    if NOW.weekday() == 2:
        first_wednesday = NOW
    elif NOW.weekday() > 2:
        delta = NOW.weekday() - 2
        first_wednesday = NOW - datetime.timedelta(days=delta)
    elif NOW.weekday() < 2:
        delta = 2 - NOW.weekday()
        first_wednesday = NOW + datetime.timedelta(days=delta)

    number_of_commits = n
    density = 8
    current_day = first_wednesday
    while number_of_commits > 0:
        deltas = [random.gauss(0, 1.5) for _ in range(density)]
        weekly_commits = [current_day - datetime.timedelta(days=delta) for delta in deltas]
        
        dates += weekly_commits

        number_of_commits -= len(weekly_commits)
        if density > 1:
            if random.randint(0, 100) > 95:
                density -= 1
        current_day -= datetime.timedelta(days=7)
    return sorted(dates)


def delete_history():
    run("git checkout --orphan fresh-start")
    run("git add -A")
    run('git commit -m "Fresh start"')
    run('git branch -D main')
    run('git branch -m main')


def main():
    delete_history()
    dates = get_dates(n=NUMBER_OF_DATES)
    for date in dates:
        path = random.choice(_PATHS)
        file = pathlib.Path(path)

        file.write_text(get_text(path), encoding='utf-8')

        run(f"git add {file}")

        env = {
            **dict(**subprocess.os.environ),
            "GIT_AUTHOR_DATE": str(date),
            "GIT_COMMITTER_DATE": str(date),
        }

        message = get_message(path)
        run(f'git commit -m "{message}"', env=env)

_ACTION = [
    "Refactor",
    "Fix",
    "Update",
    "Cleanup",
    "Improve",
    "Optimize",
    "Simplify",
    "Rework",
]

_TESTS = [
    "tests",
    "flaky test",
    "comments",
    "assertions",
]

_PYTHON = [
    "authentication flow",
    "login feature",
    "user registration",
    "password validation",
    "API client",
    "API endpoints",
    "request handling",
    "error handling",
    "input validation",
    "configuration loading",
    "environment variables",
    "logging",
    "monitoring hooks",
    "report generation",
    "export feature",
    "data processing",
    "database queries",
    "caching layer",
    "pagination logic",
    "rate limiting",
    "permissions checks",
    "feature flags",
    "test suite",
    "unit tests",
    "integration tests",
    "test fixtures",
    "test coverage",
    "build scripts",
    "dependencies",
    "project structure",
]

_PYTHON_PATH = 'src/elephant/main.py'
_JS_PATH = 'assets/main.js'

_PATHS = [
    _PYTHON_PATH,
    _JS_PATH
]

if __name__ == '__main__':
    main()
