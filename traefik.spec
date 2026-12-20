%define debug_package %{nil}

Name:           traefik
Version:        3.8.3
Release:        1%{?dist}
Summary:        The Cloud Native Application Proxy
ExclusiveArch:  x86_64

Group:          System Environment/Daemons
License:        MIT
URL:            https://traefik.io/
Source0:        https://github.com/traefik/traefik/releases/download/v%{version}/traefik_v%{version}_linux_amd64.tar.gz
Source1:        traefik.service
Source2:        traefik.sysconfig
Source3:        https://github.com/traefik/traefik/raw/v%{version}/traefik.sample.toml
Source4:        LICENSE
Source5:        sysusers-traefik.conf

BuildRequires:  systemd-units
BuildRequires:  systemd-rpm-macros
%{?sysusers_requires_compat}

Requires(pre):  shadow-utils
Requires:       systemd glibc

%description
Traefik (pronounced traffic) is a modern HTTP reverse proxy and load balancer
that makes deploying microservices easy. Traefik integrates with your existing 
infrastructure components (Docker, Swarm mode, Kubernetes, Marathon, Consul, 
Etcd, Rancher, Amazon ECS, ...) and configures itself automatically and dynamically. 
Pointing Traefik at your orchestrator should be the only configuration step you need.

%prep

%setup -c

%build

%install
install -D %{name} %{buildroot}/%{_bindir}/%{name}
install -D %{SOURCE1} %{buildroot}/%{_unitdir}/%{name}.service
install -D %{SOURCE2} %{buildroot}/%{_sysconfdir}/sysconfig/%{name}
install -D %{SOURCE3} %{buildroot}/%{_sysconfdir}/%{name}/%{name}.toml
install -D %{SOURCE4} %{buildroot}/%{_docdir}/%{name}/LICENSE
install -p -D -m 0644 %{SOURCE5} %{buildroot}%{_sysusersdir}/traefik.conf

%pre
%sysusers_create_compat %{SOURCE5}

%post
%systemd_post %{name}.service

%preun
%systemd_preun %{name}.service

%postun
%systemd_postun_with_restart %{name}.service

%clean
rm -rf %{buildroot}

%files
%defattr(-,root,root,-)
%{_sysusersdir}/traefik.conf
%attr(755, root, root) %{_bindir}/traefik
%dir %attr(750, root, %{name}) %{_sysconfdir}/%{name}
%attr(644, root, root) %{_unitdir}/%{name}.service
%config(noreplace) %attr(640, root, %{name}) %{_sysconfdir}/sysconfig/%{name}
%config(noreplace) %attr(640, root, %{name}) %{_sysconfdir}/%{name}/traefik.toml

%doc %{_docdir}/%{name}/LICENSE

%changelog
* Sun Dec 20 2026 Diftraku <diftraku@gmail.com> - 3.8.3-1
- Yeet to v3.8.3

* Tue Oct 21 2026 Diftraku <diftraku@gmail.com> - 3.7.15-1
- Yeet to v3.7.15

* Wed Feb 11 2026 Diftraku <diftraku@gmail.com> - 2.11.37-2
- Use sysusers for dynamic allocation of users with appropriate Provides

* Wed Feb 11 2026 Diftraku <diftraku@gmail.com> - 2.11.37-1
- Update to v2.11.37

* Tue Sep 16 2025 Diftraku <diftraku@gmail.com> - 2.11.29-1
- Update to v2.11.29

* Wed Jan 31 2024 Diftraku <diftraku@gmail.com> - 2.10.7-1
- Update to v2.10.7

* Sun Jul 09 2023 Diftraku <diftraku@gmail.com> - 2.10.3-1
- Update to v2.10.3

* Thu May 19 2022 Diftraku <diftraku@gmail.com> - 2.6.6-1
- Update to v2.6.6

* Fri Dec 24 2021 Diftraku <diftraku@gmail.com> - 2.5.6-2
- Add AmbientCapabilities to systemd unit

* Fri Dec 24 2021 Diftraku <diftraku@gmail.com> - 2.5.6-1
- update to v2.5.6

* Wed Apr 28 2021 Diftraku <diftraku@gmail.com> - 2.4.8-1
- update to v2.4.8

* Sat Feb 27 2021 Diftraku <diftraku@gmail.com> - 2.4.5-1
- update to v2.4.5
- use tarballed distribution

* Wed Apr 25 2018 Arun Babu Neelicattu <arun.neelicattu@gmail.com> - 1.5.4-1
- update to v1.5.4
- ensure user and group are deleted only for uninstallations

* Mon Sep 26 2016 Arun Babu Neelicattu <arun.neelicattu@gmail.com> - 1.0.2-2
- fix service syntax for configfile flag in systemd unit

* Tue Sep 20 2016 Arun Babu Neelicattu <arun.neelicattu@gmail.com> - 1.0.2-1
- initial version: v1.0.2
