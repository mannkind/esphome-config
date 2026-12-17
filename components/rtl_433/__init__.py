from esphome import automation
import esphome.codegen as cg
import esphome.config_validation as cv
from esphome.components import remote_base
from esphome.const import CONF_ID, CONF_ON_JSON_MESSAGE

DEPENDENCIES = ["remote_receiver"]

Decoder = cg.esphome_ns.namespace("rtl_433").class_(
    "Decoder", cg.Component, automation.Trigger.template(cg.std_string)
)

CONFIG_SCHEMA = cv.Schema(
    {
        cv.GenerateID(): cv.declare_id(Decoder),
        cv.Required(remote_base.CONF_RECEIVER_ID): cv.use_id(remote_base.RemoteReceiverBase),
        cv.Required(CONF_ON_JSON_MESSAGE): automation.validate_automation(single=True),
    }
).extend(cv.COMPONENT_SCHEMA)


async def to_code(config):
    decoder = cg.new_Pvariable(config[CONF_ID])
    await cg.register_component(decoder, config)
    await remote_base.register_listener(decoder, config)
    cg.add_library(
        "rtl_433_Decoder_ESP", None, "https://github.com/juanboro/rtl_433_Decoder_ESP.git"
    )
    await automation.build_automation(
        decoder, [(cg.std_string, "x")], config[CONF_ON_JSON_MESSAGE]
    )
