
#define MyAppName "DrSong Calc"
#define MyAppVersion "2.5"
#define MyAppPublisher "EDUCERE Co., Ltd."
#define MyAppExeName "calc.exe"

[Setup]
; NOTE: The value of AppId uniquely identifies this application. Do not use the same AppId value in installers for other applications.
; (To generate a new GUID, click Tools | Generate GUID inside the IDE.)
AppId={{D2519E5D-5C7B-40F8-A361-95179A38AD44}
AppName={#MyAppName}
AppVersion={#MyAppVersion}
;AppVerName={#MyAppName} {#MyAppVersion}
AppPublisher={#MyAppPublisher}
DefaultDirName={autopf}\{#MyAppName}
UninstallDisplayIcon={app}\{#MyAppExeName}
; "ArchitecturesAllowed=x64compatible" specifies that Setup cannot run
; on anything but x64 and Windows 11 on Arm.
ArchitecturesAllowed=x64compatible
; "ArchitecturesInstallIn64BitMode=x64compatible" requests that the
; install be done in "64-bit mode" on x64 or Windows 11 on Arm,
; meaning it should use the native 64-bit Program Files directory and
; the 64-bit view of the registry.
ArchitecturesInstallIn64BitMode=x64compatible
DisableProgramGroupPage=yes
; Remove the following line to run in administrative install mode (install for all users).
PrivilegesRequired=lowest
OutputDir=C:\Users\wocs\Desktop
OutputBaseFilename=DrSongCalc
SetupIconFile=C:\Users\wocs\Desktop\개발\favicon.ico
SolidCompression=yes
WizardStyle=modern windows11

[Languages]
Name: "english"; MessagesFile: "compiler:Default.isl"
Name: "korean"; MessagesFile: "compiler:Languages\Korean.isl"

[Tasks]
Name: "desktopicon"; Description: "{cm:CreateDesktopIcon}"; GroupDescription: "{cm:AdditionalIcons}"; Flags: unchecked

[Files]
Source: "C:\Users\wocs\Desktop\개발\dist\calc\{#MyAppExeName}"; DestDir: "{app}"; Flags: ignoreversion
Source: "C:\Users\wocs\Desktop\개발\dist\calc\_internal\*"; DestDir: "{app}\_internal"; Flags: ignoreversion recursesubdirs createallsubdirs
; NOTE: Don't use "Flags: ignoreversion" on any shared system files
Source: "C:\Users\wocs\Desktop\개발\slides\slide1.bmp"; Flags: dontcopy
Source: "C:\Users\wocs\Desktop\개발\slides\slide2.bmp"; Flags: dontcopy
Source: "C:\Users\wocs\Desktop\개발\slides\slide3.bmp"; Flags: dontcopy
Source: "C:\Users\wocs\Desktop\개발\slides\slide4.bmp"; Flags: dontcopy

[Icons]
Name: "{autoprograms}\{#MyAppName}"; Filename: "{app}\{#MyAppExeName}"
Name: "{autodesktop}\{#MyAppName}"; Filename: "{app}\{#MyAppExeName}"; Tasks: desktopicon

[Run]
Filename: "{app}\{#MyAppExeName}"; Description: "{cm:LaunchProgram,{#StringChange(MyAppName, '&', '&&')}}"; Flags: nowait postinstall skipifsilent

[Code]
var
  SlideImage: TBitmapImage;
  CurrentSlide: Integer;

procedure ShowSlide(Index: Integer);
var
  FileName: String;
begin
  if Index = CurrentSlide then Exit;
  if Index < 1 then Index := 1;
  if Index > 4 then Index := 4;
  FileName := ExpandConstant('{tmp}\slide' + IntToStr(Index) + '.bmp');
  if FileExists(FileName) then
  begin
    SlideImage.Bitmap.LoadFromFile(FileName);
    CurrentSlide := Index;
    SlideImage.Refresh;
  end;
end;

procedure InitializeWizard;
var
  I, TopPos, AvailH, AvailW, BoxW, BoxH: Integer;
begin
  for I := 1 to 4 do
    ExtractTemporaryFile('slide' + IntToStr(I) + '.bmp');

  CurrentSlide := 0;
  TopPos := WizardForm.ProgressGauge.Top + WizardForm.ProgressGauge.Height + 12;
  AvailH := WizardForm.InstallingPage.Height - TopPos - 4;
  AvailW := WizardForm.ProgressGauge.Width;

  BoxW := AvailW;
  BoxH := (BoxW * 9) div 16;
  if BoxH > AvailH then
  begin
    BoxH := AvailH;
    BoxW := (BoxH * 16) div 9;
  end;

  SlideImage := TBitmapImage.Create(WizardForm);
  SlideImage.Parent := WizardForm.InstallingPage;
  SlideImage.Left := WizardForm.ProgressGauge.Left + ((AvailW - BoxW) div 2);
  SlideImage.Top := TopPos + ((AvailH - BoxH) div 2);
  SlideImage.Width := BoxW;
  SlideImage.Height := BoxH;
  SlideImage.Stretch := True;
  SlideImage.Visible := True;

  ShowSlide(1);
end;

procedure HoldSlide(SlideIdx: Integer; Msg: String; DurationMs: Integer; StartPct, EndPct: Integer);
var
  Steps, I, PosVal: Integer;
begin
  ShowSlide(SlideIdx);
  WizardForm.FilenameLabel.Caption := Msg;
  Steps := DurationMs div 100;
  if Steps < 1 then Steps := 1;
  for I := 1 to Steps do
  begin
    PosVal := StartPct + ((EndPct - StartPct) * I) div Steps;
    WizardForm.ProgressGauge.Position := PosVal;
    WizardForm.Update;
    Sleep(100);
  end;
end;

procedure CurStepChanged(CurStep: TSetupStep);
begin
  if CurStep = ssPostInstall then
  begin
    WizardForm.ProgressGauge.Min := 0;
    WizardForm.ProgressGauge.Max := 100;
    HoldSlide(1, 'DrSongCalc 핵심 엔진 구성 중...', 2000, 15, 35);
    HoldSlide(2, '중환자실(ICU) 지속주입 약물 데이터 불러오는 중...', 3000, 35, 60);
    HoldSlide(3, '주사제 희석 · 신기능 감량 프로토콜 최적화 중...', 3000, 60, 85);
    HoldSlide(4, '테마 및 오프라인 환경 마무리 중...', 3000, 85, 100);
  end;
end;

