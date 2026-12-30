return {
	name = "NightMarket_CozyFestivalMalam",
	default_look = "festival_night",
	looks = {
		festival_night = {
			Lighting = {
				ClockTime = 20.5,
				Brightness = 1.15,
				Ambient = {78, 66, 56},
				OutdoorAmbient = {108, 100, 118},
				ColorShift_Top = {24, 20, 32},
				ColorShift_Bottom = {16, 12, 8},
				EnvironmentDiffuseScale = 0.65,
				EnvironmentSpecularScale = 0.35,
				GlobalShadows = true,
				ShadowSoftness = 0.4,
				ExposureCompensation = 0.35
			},
			Atmosphere = {
				Density = 0.22,
				Offset = 0.14,
				Color = {56, 62, 92},
				Decay = {72, 56, 48},
				Glare = 0.08,
				Haze = 0.65
			},
			Sky = {
				StarCount = 2500,
				CelestialBodiesShown = true,
				MoonAngularSize = 11
			},
			ColorCorrection = {
				Brightness = 0.02,
				Contrast = 0.08,
				Saturation = 0.1,
				TintColor = {255, 246, 232}
			},
			Bloom = {
				Intensity = 0.35,
				Size = 18,
				Threshold = 1.35
			}
		}
	},
	tween = 1.2,
	zones = false,
	flashlight = nil,
	flicker = {},
	blackout = {
		mains_tag = "Mains",
		look = nil,
		emergency_tag = "Emergency"
	},
	calibration = false
}
