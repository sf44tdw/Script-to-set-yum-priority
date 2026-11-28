%{!?package_version:%global package_version 0.1.0}

Name:           set-yum-priority
Version:        %{package_version}
Release:        1
Summary:        Set the priority of enabled DNF repositories
License:        LicenseRef-Unknown
URL:            https://github.com/sf44tdw/Script-to-set-yum-priority
Source0:        set-yum-priority.sh
Source1:        README.md
BuildArch:      noarch
Requires:       /usr/bin/dnf
Requires:       /usr/bin/rpm

%description
Interactively set or display the priority of enabled DNF repositories.

%install
install -Dpm 0755 "%{SOURCE0}" "%{buildroot}%{_bindir}/set-yum-priority.sh"
install -Dpm 0644 "%{SOURCE1}" "%{buildroot}%{_docdir}/%{name}/README.md"

%files
%{_bindir}/set-yum-priority.sh
%doc %{_docdir}/%{name}/README.md
