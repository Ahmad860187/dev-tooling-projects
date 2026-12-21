# installers

A Hello World program packaged for two platforms: a C++ build for Windows shipped as an MSI, and a C build for Linux shipped as a .deb.

## Windows: MSI with WiX

Compile with MinGW g++:

```powershell
cd windows
g++ -static -o helloworld.exe helloworld.cpp
```

Build the MSI with WiX Toolset v3:

```powershell
candle Product.wxs
light Product.wixobj -sice:ICE91 -o helloworld.msi
```

ICE91 is only a warning about per-user folders, so it is suppressed.

`Product.wxs` installs per user, with no admin rights needed. It has two features: the program, and the docs (this README plus `help.txt`). It also handles upgrades and removes its folders on uninstall.

```powershell
msiexec /i helloworld.msi /qb
& "$env:LOCALAPPDATA\Programs\HelloWorld\helloworld.exe"
msiexec /x helloworld.msi
```

## Linux: .deb with dpkg

```bash
cd linux
gcc -o helloworld helloworld.c
mkdir -p myapp/DEBIAN myapp/usr/local/bin myapp/usr/share/doc/myapp
cp helloworld myapp/usr/local/bin/
cp ../README.md user_guide.txt myapp/usr/share/doc/myapp/
cp control myapp/DEBIAN/control
dpkg -b myapp helloworld.deb

sudo dpkg -i helloworld.deb
helloworld
sudo dpkg -r helloworld
```
