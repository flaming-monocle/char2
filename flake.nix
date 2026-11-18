{
  description = "TTRPG Character Manager Dev Environment";

  inputs = {
    nixpkgs.url = "github:Nixos/nixpkgs/nixos-unstable";
  };

  outputs =
    { self, nixpkgs }:
    let
      system = "x86_64-linux"; # Adjust if using ARM/Mac
      pkgs = import nixpkgs { inherit system; };
    in
    {
      devShells.${system}.default = pkgs.mkShell {
        packages = [
          (pkgs.python3.withPackages (
            ps: with ps; [
              pyqt6
              # Add other libs here, like 'requests' or 'pandas'
            ]
          ))
        ];

        # This part is crucial for GUI apps. It tells the app
        # where to find the graphics drivers on your system.
        shellHook = ''
          export QT_QPA_PLATFORM=xcb
          echo "TTRPG Dev Shell Active. Run your app with: python main.py"

          export XCURSOR_THEME="default"
          export XCURSOR_SIZE="24"
          export QT_AUTO_SCREEN_SCALE_FACTOR=0
          export QT_SCALE_FACTOR=1
        '';
      };
    };
}
