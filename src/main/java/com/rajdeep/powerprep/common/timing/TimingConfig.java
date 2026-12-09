package com.rajdeep.powerprep.common.timing;

import com.zaxxer.hikari.HikariDataSource;
import org.springframework.beans.factory.config.BeanPostProcessor;
import org.springframework.context.annotation.Bean;
import org.springframework.context.annotation.Configuration;

@Configuration
class TimingConfig {
    /** Plugs the timing into the Hikari pool before it starts. The data source itself is not wrapped. */
    @Bean
    static BeanPostProcessor hikariTiming() {
        return new BeanPostProcessor() {
            @Override
            public Object postProcessBeforeInitialization(Object bean, String beanName) {
                if (bean instanceof HikariDataSource h) h.setMetricsTrackerFactory(new TimingMetrics());
                return bean;
            }
        };
    }
}
