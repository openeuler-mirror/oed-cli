# oed-cli — RPM spec for the `oed` CLI (https://atomgit.com/openeuler/oed-cli).
#
# Source0 is a local tarball named %%{name}-%%{version}.tar.gz with a single
# top-level directory %%{name}-%%{version}. Create it from a git checkout:
#
#   git archive --format=tar.gz --prefix=oed-cli-<version>/ \
#       -o ~/rpmbuild/SOURCES/oed-cli-<version>.tar.gz HEAD
#
# Then build on openEuler (or inside an openEuler container):
#
#   dnf install -y dnf-plugins-core     # provides `dnf builddep`
#   dnf builddep -y oed-cli.spec && rpmbuild -ba oed-cli.spec
#
# (Some openEuler build images wrap /usr/bin/rpmbuild in a one-shot bootstrap
# shim: the first call fails with "/.build.command: No such file" and replaces
# itself; the second call onwards runs the real rpmbuild.)
#
# Known gap: python3-msal is a hard runtime dependency (auth.py imports it at
# module level) and is not packaged in openEuler 26.09 yet, so the built RPM
# cannot be installed until python3-msal is available in a repo.

Name:           oed-cli
Version:        0.3.2
Release:        1
Summary:        One CLI for every openEuler Infra service, auto-discovered and JSON-first
License:        Apache-2.0
URL:            https://atomgit.com/openeuler/oed-cli
Source0:        %{name}-%{version}.tar.gz
BuildArch:      noarch

BuildRequires:  python3-devel
BuildRequires:  python3-pip
BuildRequires:  pyproject-rpm-macros
BuildRequires:  python3-setuptools
BuildRequires:  python3-wheel
# Needed by %%check only: the test suite imports the package and its runtime deps.
BuildRequires:  python3-pytest
BuildRequires:  python3-click
BuildRequires:  python3-httpx
BuildRequires:  python3-msal
BuildRequires:  python3-keyring

Requires:       python3-click
Requires:       python3-httpx
Requires:       python3-msal
Requires:       python3-keyring

%description
`oed` is the unified command line for every openEuler Infra service: CVE
advisories, packages, forums, mailman, search, repositories, issues, AtomGit
and more. It ships no static command table; at runtime it reads the openEuler
Infra Discovery Service and builds its command surface from each service's
OpenAPI spec, so new services need no `oed` upgrade.

Every call prints a single JSON object on stdout and uses deterministic exit
codes (0 success, 1 user error, 2 network, 3 upstream, 4 not found), which
makes it safe to pipe into `jq` and convenient for AI agents and scripts.

%prep
%autosetup -n %{name}-%{version}

%build
%pyproject_build

%install
%pyproject_install

%check
%pytest

%files
%license LICENSE
%doc README.md README_cn.md
%{_bindir}/oed
%{python3_sitelib}/oed_cli/
%{python3_sitelib}/oed_cli-*.dist-info/

%changelog
* Tue Dec 15 2026 Shinwell Hu <huxinwei@huawei.com> - 0.3.2-1
- Initial package of oed-cli 0.3.2
