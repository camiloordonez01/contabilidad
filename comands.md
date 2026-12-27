tunnel postgres staging
ssh -N -o ExitOnForwardFailure=yes -L 127.0.0.1:55434:127.0.0.1:55432 -i ".\ssh\vps\admin\.ssh" deploy@84.46.245.231