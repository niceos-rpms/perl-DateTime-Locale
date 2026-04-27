Name:           perl-DateTime-Locale
Version:        1.45
Release:        1%{?dist}
Summary:        Localization support for DateTime.pm
Summary(ru):    Локализация для DateTime.pm
# RU: Хотя лицензия CLDR иногда указывается как "MIT", по смыслу она ближе к Unicode-DFS-2015.
# EN: Although the CLDR license is sometimes listed as "MIT", in practice it is closer to Unicode-DFS-2015.
# RU: Часть модулей под DateTime/Locale: Unicode (данные CLDR).
# EN: Some modules under DateTime/Locale: Unicode (CLDR data).
# RU: LICENSE.cldr: Unicode.
# EN: LICENSE.cldr: Unicode.
# RU: Остальные файлы: GPL-1.0-or-later OR Artistic-1.0-Perl.
# EN: Remaining files: GPL-1.0-or-later OR Artistic-1.0-Perl.
License:        ( GPL-1.0-or-later OR Artistic-1.0-Perl ) AND Unicode-DFS-2015
URL:            https://metacpan.org/release/DateTime-Locale
Source0:        https://cpan.metacpan.org/authors/id/D/DR/DROLSKY/DateTime-Locale-%{version}.tar.gz

Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}

BuildArch:      noarch

# RU: Убираем недоопределённые зависимости от генераторов.
# EN: Drop under-specified generator dependencies.
%global         __requires_exclude %{?__requires_exclude:%__requires_exclude|}^perl\\(Dist::CheckConflicts\\)$

BuildRequires:  make
BuildRequires:  perl
BuildRequires:  perl(Config)
BuildRequires:  perl(ExtUtils::MakeMaker) >= 6.76
BuildRequires:  perl(File::ShareDir)
BuildRequires:  perl(File::ShareDir::Install) >= 0.06
BuildRequires:  perl(List::Util) >= 1.45
BuildRequires:  perl(namespace::autoclean) >= 0.19
BuildRequires:  perl(Params::ValidationCompiler) >= 0.13
BuildRequires:  perl(Specio::Declare)
BuildRequires:  perl(Specio::Library::String)

Requires:       perl(Dist::CheckConflicts) >= 0.02

# RU: Конфликт с очень старыми сборками, где Locale был в составе DateTime.
# EN: Conflicts with very old builds where Locale was bundled inside DateTime.
Conflicts:      perl-DateTime <= 1:0.7000-3.fc16

%description
DateTime::Locale is primarily a factory for the various locale sub-classes. It also provides functions for getting information on all the available locales.

%description -l ru
DateTime::Locale в первую очередь является фабрикой для различных подклассов локалей. Также модуль предоставляет функции для получения информации обо всех доступных локалях.

%prep
%autosetup -n DateTime-Locale-%{version}

%build
PERL_MM_USE_DEFAULT=1 \
%{__perl} Makefile.PL \
    INSTALLDIRS=vendor \
    NO_PACKLIST=1 \
    NO_PERLLOCAL=1
%make_build

%install
%make_install

find %{buildroot} -type f -name perllocal.pod -delete
%perl_process_packlist
find %{buildroot} -type f -name '*.bs' -size 0 -delete
%perl_gen_filelist

%{_fixperms} -c %{buildroot}

%files -f %{name}.files
%license LICENSE LICENSE.cldr
%doc Changes CONTRIBUTING.md README.md

%changelog
* Tue Jan 20 2026 NiceOS Team <niceos@ncsgp.ru> - 1.45-1
- Initial build for NiceOS (Первая сборка для НАЙС.ОС)
