%global tl_name nstc-proposal
%global tl_revision 72795

Name:		texlive-%{tl_name}
Epoch:		1
Version:	1.0
Release:	%{tl_revision}.1
Summary:	LaTeX classes for preparing grant proposals to National Science and Technolog...
Group:		Publishing
URL:		https://www.ctan.org/tex-archive/macros/latex/contrib/nstc-proposal
License:	lppl1.3c
Source0:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/nstc-proposal.r%{tl_revision}.tar.xz
Source1:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/nstc-proposal.doc.r%{tl_revision}.tar.xz
Source2:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/nstc-proposal.source.r%{tl_revision}.tar.xz
BuildArch:	noarch
BuildSystem:	texlive
Provides:	texlive(%{tl_name}) = %{tl_revision}

%description
This package consists of LaTeX classes for preparing grant proposals to
the National Science and Technology Council, Taiwan, that is: CM03 CM302
which support typesetting in both Chinese and English and are compatible
with pdfLaTeX and XeTeX.

