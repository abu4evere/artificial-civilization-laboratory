# Adding the creator's PC in Uzbekistan to the compute pool (prepared 29 Nov 2026; not done yet, the PC is off)

The creator chose option 1 (the assistant runs studies on it over SSH, like the clouds). It is in another country, so
Tailscale links it to the laptop. Steps (the creator or someone at that PC; logins are the creator's, never the assistant's):
1. PowerShell as Administrator on that PC: install and start Windows' OpenSSH Server, add the laptop's PUBLIC key
   (~/.ssh/mindlab_cloud.pub, "ssh-ed25519 AAAAC3NzaC1lZDI1NTE5AAAAIALgPqilEIL5pTB1OEqYknBLZmRj3pYOta2f0wL0VOki
   mindlab-cloud") to C:\ProgramData\ssh\administrators_authorized_keys (icacls: Administrators and SYSTEM only) and to
   %USERPROFILE%\.ssh\authorized_keys, set no sleep on AC power, print whoami and the IPv4 address (the exact script is
   in the chat of 29 Nov 2026 and below).
2. winget install -e --id Python.Python.3.14; then py -m pip install numpy==2.5.3 scipy pillow imageio.
3. Tailscale on that PC and on the laptop, the creator's account on both; send the assistant the PC's 100.x address
   and username.
Then: test ssh, copy the Mind Lab code, record the machine (CPU, Python, numpy) for every run, and run at low priority
with a few slots if the family uses the PC (its owners must agree; electricity and heat). Uzbekistan is UTC+5.

    Add-WindowsCapability -Online -Name OpenSSH.Server~~~~0.0.1.0
    Start-Service sshd
    Set-Service -Name sshd -StartupType Automatic
    $key = 'ssh-ed25519 AAAAC3NzaC1lZDI1NTE5AAAAIALgPqilEIL5pTB1OEqYknBLZmRj3pYOta2f0wL0VOki mindlab-cloud'
    $f = 'C:\ProgramData\ssh\administrators_authorized_keys'
    Add-Content -Path $f -Value $key
    icacls $f /inheritance:r /grant "Administrators:F" /grant "SYSTEM:F"
    New-Item -ItemType Directory -Force "$env:USERPROFILE\.ssh" | Out-Null
    Add-Content -Path "$env:USERPROFILE\.ssh\authorized_keys" -Value $key
    powercfg /change standby-timeout-ac 0
    powercfg /change hibernate-timeout-ac 0
    whoami
    ipconfig | findstr IPv4

## Done 2 Dec 2026
Connected: desktop-b9pa260, Tailscale 100.97.127.29, user selim (key ~/.ssh/mindlab_cloud), Ryzen 5 5600 6 cores / 12 threads, 16 GB, Python 3.14.10, numpy 2.5.3. Code to go in E:\mindlab. Run at low priority, a few slots.
