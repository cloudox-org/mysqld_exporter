%global debug_package %{nil}
%global user prometheus
%global group prometheus

Name: mysqld_exporter
Version: 0.21.0
Release: 2%{?dist}
Summary: Prometheus exporter for MySQL server metrics
License: ASL 2.0
URL:     https://github.com/prometheus/mysqld_exporter

Source0: https://github.com/prometheus/mysqld_exporter/releases/download/v%{version}/%{name}-%{version}.linux-amd64.tar.gz
Source1: %{name}.unit
Source2: %{name}.default

%{?systemd_requires}
Requires(pre): shadow-utils

%description
Prometheus exporter for MySQL server metrics. Supported MySQL versions: 5.5 and up.
NOTE: Not all collection methods are supported on MySQL < 5.6

%prep
%setup -q -n %{name}-%{version}.linux-amd64

%build
/bin/true

%install
mkdir -vp %{buildroot}%{_sharedstatedir}/prometheus
install -D -m 755 %{name} %{buildroot}%{_bindir}/%{name}
install -D -m 644 %{SOURCE2} %{buildroot}%{_sysconfdir}/default/%{name}
install -D -m 644 %{SOURCE1} %{buildroot}%{_unitdir}/%{name}.service

%pre
getent group prometheus >/dev/null || groupadd -r prometheus
getent passwd prometheus >/dev/null || \
useradd -r -g prometheus -d %{_sharedstatedir}/prometheus -s /sbin/nologin -c "Prometheus services" prometheus
exit 0

%post
%systemd_post %{name}.service

%preun
%systemd_preun %{name}.service

%postun
%systemd_postun %{name}.service

%files
%defattr(-,root,root,-)
%{_bindir}/%{name}
%config(noreplace) %{_sysconfdir}/default/%{name}
%dir %attr(755, %{user}, %{group}) %{_sharedstatedir}/prometheus
%{_unitdir}/%{name}.service

%changelog
* Sat Nov 28 2026 Ivan Garcia <igarcia@cloudox.org> - 0.21.0-2
- Sign RPMs with the packages@cloudox.org GPG key (CADB06584F4D48AB)
* Sat Nov 28 2026 Ivan Garcia <igarcia@cloudox.org> - 0.21.0-1
- Update to 0.21.0
- Publish RPMs as GitHub release assets instead of copying them over SSH
- [CHANGE] BREAKING: Selected mysql_global_status_* and mysql_slave_status_* metrics
  now expose Counter or Gauge types instead of Untyped #1099
- [FEATURE] Add the optional info_schema.innodb_trx collector for active transaction
  counts and oldest transaction age by state #1087
- [FEATURE] Add the optional info_schema.schema_size collector, exporting data and
  index size per schema #1091
- [ENHANCEMENT] Type selected global and replica status metrics as counters or gauges #1099
- [BUGFIX] Allow literal dollar signs in configuration-file passwords by escaping
  them as $$ #1005
- [BUGFIX] Preserve HTTP/2 negotiation across web TLS configuration reloads #1089
- [BUGFIX] Parse the binary log file number after the final dot when the basename
  contains dots #1095
* Fri Sep 04 2026 Ivan Garcia <igarcia@cloudox.org> - 0.20.0-1
- Update to 0.20.0
* Tue Mar 31 2026 Ivan Garcia <igarcia@cloudox.org> - 0.19.0-1
- Initial packaging for the 0.19.0 branch
