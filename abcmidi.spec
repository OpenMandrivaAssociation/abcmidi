Summary:	Tool for processing ABC music notation files
Name:		abcmidi
Version:	2026.11.20
Release:	1
License:	GPLv2+
Group:		Sound
Url:		https://ifdo.ca/~seymour/runabc/top.html
# Upstream zip is https://sourceforge.net/projects/abcmidi/files/abcMIDI-%%{version}.zip
# and unpacks as abcmidi/. The stored tarball renames that directory to %%{name}-%%{version}.
Source0:	%{name}-%{version}.tar.gz
# Avoid automatic install of docs: we take them with our %%doc macro
Patch0:		abcmidi-2025.06.27-dont-install-docs.patch
BuildSystem:	autotools
BuildRequires:	autoconf
BuildRequires:	automake

%description
The abcMIDI package contains four programs:
* abc2midi to convert ABC music notation to midi;
* midi2abc to convert midi files to (a first approximation to) the
   corresponding ABC;
* abc2abc to reformat and/or transpose ABC files;
* yaps to typeset ABC files as PostScript.

%prep -a
rm -f configure makefile || die
# Upstream's non-debug path appends -O2. Keep rpm optflags and pin
# gnu89: the sources still use K&R empty parameter lists, which C23 rejects.
sed -i -e 's/-O2/-std=gnu89/' configure.ac || die
autoreconf -vfi
sed -i -e 's|doc/\*|../doc/*|g' Makefile.in

%files
%doc README.md doc/AUTHORS doc/CHANGES doc/abcguide.txt doc/history.txt doc/readme.txt
%{_bindir}/*
%{_mandir}/man1/*.1*
