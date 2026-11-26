@ECHO OFF

pushd %~dp0

REM Command file for Sphinx documentation

if "%SPHINXBUILD%" == "" (
	set SPHINXBUILD=sphinx-build
)
set SOURCEDIR=.
set BUILDDIR=_build

%SPHINXBUILD% >NUL 2>NUL
if errorlevel 9009 (
	echo.
	echo.The 'sphinx-build' command was not found. Make sure you have Sphinx
	echo.installed, then set the SPHINXBUILD environment variable to point
	echo.to the full path of the 'sphinx-build' executable. Alternatively you
	echo.may add the Sphinx directory to PATH.
	echo.
	echo.If you don't have Sphinx installed, grab it from
	echo.https://www.sphinx-doc.org/
	exit /b 1
)

if "%1" == "" goto help
if "%1" == "clean" goto clean

@RD /S /Q "%BUILDDIR%\api_tmp" >NUL 2>NUL
sphinx-apidoc -ePT -o "%BUILDDIR%\api_tmp" ..\flexget
python -c "import pathlib; src, dst = pathlib.Path(r'%BUILDDIR%\api_tmp'), pathlib.Path('api'); dst.mkdir(exist_ok=True); [dst.joinpath(f.name).write_bytes(f.read_bytes()) for f in src.iterdir() if f.is_file() and (not dst.joinpath(f.name).exists() or dst.joinpath(f.name).read_bytes() != f.read_bytes())]; [f.unlink() for f in dst.iterdir() if f.is_file() and not src.joinpath(f.name).exists()]"
@RD /S /Q "%BUILDDIR%\api_tmp" >NUL 2>NUL

%SPHINXBUILD% -M %1 %SOURCEDIR% %BUILDDIR% %SPHINXOPTS% %O% -W
goto end

:help
%SPHINXBUILD% -M help %SOURCEDIR% %BUILDDIR% %SPHINXOPTS% %O%
goto end

:clean
%SPHINXBUILD% -M clean %SOURCEDIR% %BUILDDIR% %SPHINXOPTS% %O%
@RD /S /Q api >NUL 2>NUL

:end
popd
