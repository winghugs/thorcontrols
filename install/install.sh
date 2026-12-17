#!/bin/bash
if [ ! -d $HOME/.config/systemd/user/ ]; then
		mkdir -p $HOME/.config/systemd/user
fi

if [ ! -d $HOME/.local/bin/ ]; then
		mkdir -p $HOME/.local/bin
fi

cp ./bin/thorcontrols-toggle $HOME/.local/bin
cp ./systemd/thorcontrols.service $HOME/.config/systemd/user/thorcontrols.service
systemctl --user enable thorcontrols
systemctl --user start thorcontrols
