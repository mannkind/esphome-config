#pragma once

#include "esphome/components/remote_base/remote_base.h"
#include "esphome/core/automation.h"
#include "esphome/core/component.h"
#include <signalDecoder.h>

namespace esphome::rtl_433 {

class Decoder : public Component, public remote_base::RemoteReceiverListener, public Trigger<std::string> {
 public:
  void setup() override {
    decoder_.setCallback([](char *message, void *context) {
      auto *self = static_cast<Decoder *>(context);
      self->defer([self, message]() {
        self->trigger(std::string(message));
        free(message);
      });
    });
    decoder_.rtlSetup();
  }

  bool on_receive(remote_base::RemoteReceiveData data) override {
    if (data.size() < 10)
      return false;

    const auto &raw = data.get_raw_data();
    timings_.assign(raw.begin(), raw.end());
    decoder_.processRaw(timings_, this);
    return true;
  }

 private:
  rtl_433_Decoder decoder_;
  remote_base::RawTimings timings_;
};

}  // namespace esphome::rtl_433
